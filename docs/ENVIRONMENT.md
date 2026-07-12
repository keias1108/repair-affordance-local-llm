# Recorded environment

## Primary runtime

```text
Python: 3.12.3
Platform: Linux-6.6.87.2-microsoft-standard-WSL2-x86_64-with-glibc2.39
Ollama: 0.30.11
```

## Primary model

```text
tag: gemma4:12b (local Ollama tag; official upstream-name status unresolved)
architecture: gemma4
parameters: 11.9B
quantization: Q4_K_M
context length: 262144
embedding length: 3840
capabilities reported locally: completion, vision, audio, tools, thinking
```

Recorded paired-protocol model digest:

```text
4eb23ef187e2c5462566d6a1d3bbbc2f1346d0b4327cbb66d58fffbcc9b2b05c
```

Current local Ollama blob identifiers at package preparation time:

```text
sha256-1278394b693672ac2799eadc9a83fd98259a6a88a40acfb1dcaa6c6fc895a606
sha256-675ad6e68101ca9413ec806855c452362f0213f2dfc5800996b086fdb8119842
```

The model weights and blobs are not included. The author must confirm a public
model source or rebuild recipe before publication.

## Python dependencies

See `requirements.txt` and `pyproject.toml`:

```text
Flask>=3.0,<4
requests>=2.31,<3
pytest>=8,<9
```

## Sandbox

The final safe builtin set is defined in `frontier_garden/policy_runtime.py`.
The standard builtin `next` was added after a preregistered run exposed its
absence. Historical strict and post-hoc results are preserved separately.
