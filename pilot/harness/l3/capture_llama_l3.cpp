#include "ggml-backend.h"
#include "json-schema-to-grammar.h"
#include "llama.h"

#include <algorithm>
#include <cmath>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <iterator>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

namespace fs = std::filesystem;

struct Capture {
    bool enabled = false;
    std::vector<std::vector<float>> layers;
    std::string error;
};

static bool capture_layer(ggml_tensor * tensor, bool ask, void * data) {
    auto & capture = *static_cast<Capture *>(data);
    const std::string name = ggml_get_name(tensor);
    if (ask) {
        return capture.enabled && name.rfind("l_out-", 0) == 0;
    }
    try {
        const int layer = std::stoi(name.substr(6));
        auto & values = capture.layers.at(layer);
        if (tensor->type != GGML_TYPE_F32 || tensor->ne[0] != int64_t(values.size())
                || tensor->nb[0] != sizeof(float) || tensor->ne[1] < 1
                || tensor->ne[2] != 1 || tensor->ne[3] != 1) {
            throw std::runtime_error("Unexpected activation shape or dtype for " + name);
        }
        if (!std::isnan(values.front())) {
            throw std::runtime_error("Duplicate layer capture for " + name);
        }
        ggml_backend_tensor_get(tensor, values.data(), (tensor->ne[1] - 1) * tensor->nb[1],
                                values.size() * sizeof(float));
        return true;
    } catch (const std::exception & error) {
        capture.error = error.what();
        return false;
    }
}

static std::string read_file(const fs::path & path) {
    std::ifstream stream(path, std::ios::binary);
    if (!stream) {
        throw std::runtime_error("Cannot read " + path.string());
    }
    return {std::istreambuf_iterator<char>(stream), std::istreambuf_iterator<char>()};
}

static std::vector<llama_token> tokenize(const llama_vocab * vocab, const std::string & prompt) {
    const int required = -llama_tokenize(vocab, prompt.data(), prompt.size(), nullptr, 0, true, true);
    if (required <= 0) {
        throw std::runtime_error("Prompt could not be tokenized");
    }
    std::vector<llama_token> tokens(required);
    if (llama_tokenize(vocab, prompt.data(), prompt.size(), tokens.data(), required, true, true) != required) {
        throw std::runtime_error("Prompt token count changed");
    }
    return tokens;
}

static void replay(llama_context * ctx, const llama_vocab * vocab, Capture & capture, const fs::path & input,
                   bool collect = true) {
    auto tokens = tokenize(vocab, read_file(input / "prompt.txt"));
    if (tokens.size() > 1920) {
        throw std::runtime_error("Prompt exceeds the capture context budget");
    }
    const auto schema = common_json::parse(read_file(input / "schema.json"));
    const auto grammar = json_schema_to_grammar(schema, true);
    const auto sampler = std::unique_ptr<llama_sampler, decltype(&llama_sampler_free)>(
        llama_sampler_chain_init(llama_sampler_chain_default_params()), llama_sampler_free);
    auto * grammar_sampler = llama_sampler_init_grammar(vocab, grammar.c_str(), "root");
    if (!grammar_sampler) {
        throw std::runtime_error("Cannot initialize the response grammar");
    }
    llama_sampler_chain_add(sampler.get(), grammar_sampler);
    llama_sampler_chain_add(sampler.get(), llama_sampler_init_greedy());
    llama_memory_clear(llama_get_memory(ctx), true);
    for (auto & vector : capture.layers) {
        std::fill(vector.begin(), vector.end(), NAN);
    }
    // The single-sequence batch computes logits for the last input token.
    capture.enabled = collect;
    if (llama_decode(ctx, llama_batch_get_one(tokens.data(), tokens.size())) || !capture.error.empty()) {
        throw std::runtime_error("Prompt decoding failed: " + capture.error);
    }
    capture.enabled = false;
    if (collect) {
        std::ofstream activations(input / "activations.f32", std::ios::binary);
        for (const auto & vector : capture.layers) {
            if (!std::all_of(vector.begin(), vector.end(), [](float value) { return std::isfinite(value); })) {
                throw std::runtime_error("Missing or non-finite activations");
            }
            activations.write(reinterpret_cast<const char *>(vector.data()), vector.size() * sizeof(float));
        }
        if (!activations) {
            throw std::runtime_error("Cannot save activations");
        }
    }

    std::string response;
    for (int i = 0; i < 128; ++i) {
        auto token = llama_sampler_sample(sampler.get(), ctx, -1);
        if (llama_vocab_is_eog(vocab, token)) {
            break;
        }
        char buffer[1024];
        const int length = llama_token_to_piece(vocab, token, buffer, sizeof(buffer), 0, false);
        if (length < 0) {
            throw std::runtime_error("Output token exceeded the buffer");
        }
        response.append(buffer, length);
        if (llama_decode(ctx, llama_batch_get_one(&token, 1))) {
            throw std::runtime_error("Answer decoding failed");
        }
    }
    const auto answer = common_json::parse(response);
    std::ofstream record(input / "replay.json");
    record << common_json{
        {"prompt_tokens", tokens.size()}, {"last_prompt_token", tokens.back()},
        {"layers", capture.layers.size()}, {"width", capture.layers.front().size()},
        {"response", answer},
    }.dump(2) << "\n";
    if (!record) {
        throw std::runtime_error("Cannot save replay response");
    }
}

int main(int argc, char ** argv) {
    if (argc < 3) {
        std::cerr << "Usage: capture_llama_l3 MODEL.gguf CASE_DIRECTORY... | --interactive\n";
        return 2;
    }
    try {
        llama_backend_init();
        ggml_backend_load_all();
        auto model_params = llama_model_default_params();
        model_params.n_gpu_layers = -1;
        const auto model = std::unique_ptr<llama_model, decltype(&llama_model_free)>(
            llama_model_load_from_file(argv[1], model_params), llama_model_free);
        if (!model) {
            throw std::runtime_error("Cannot load checkpoint");
        }
        Capture capture;
        capture.layers.assign(llama_model_n_layer(model.get()), std::vector<float>(llama_model_n_embd(model.get())));
        auto params = llama_context_default_params();
        params.n_ctx = 2048;
        params.n_batch = 2048;
        params.n_ubatch = 2048;
        params.cb_eval = capture_layer;
        params.cb_eval_user_data = &capture;
        const auto ctx = std::unique_ptr<llama_context, decltype(&llama_free)>(
            llama_init_from_model(model.get(), params), llama_free);
        if (!ctx) {
            throw std::runtime_error("Cannot create model context");
        }
        if (argc == 3 && std::string(argv[2]) == "--interactive") {
            std::string line;
            while (std::getline(std::cin, line)) {
                const fs::path input(line);
                replay(ctx.get(), llama_model_get_vocab(model.get()), capture, input, fs::exists(input / "capture"));
                std::cout << "ok" << std::endl;
            }
            return 0;
        }
        for (int i = 2; i < argc; ++i) {
            replay(ctx.get(), llama_model_get_vocab(model.get()), capture, argv[i]);
            std::cout << fs::path(argv[i]).filename() << ": captured " << capture.layers.size() << " layers\n";
        }
    } catch (const std::exception & error) {
        std::cerr << error.what() << "\n";
        return 1;
    }
}
