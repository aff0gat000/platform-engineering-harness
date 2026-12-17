# Optional model recommendation

This experimental feature is optional; no catalog is needed for the core harness. The CLI rejects catalogs over 1 MB, duplicate JSON keys and non-finite JSON constants.

The harness works with a human, a subscription-based coding agent, or an API-backed runtime. It cannot inspect subscription entitlements, list live models, switch the active chat model, enforce provider billing, or invoke an AI API. An authorized adapter or operator supplies the local catalog. The default is advisory auto-selection; manual selection uses the same eligibility gates. No AI is required for deterministic checks.

Run the synthetic example from the repository root (values and model IDs are fictional):

```sh
python3 scripts/select_model.py examples/model-catalog.json --task implementation --risk standard --input-tokens 10000 --output-tokens 2000 --budget 0.10
```

To request a specific eligible model, append `--model example-balanced`. Exit status 1 means no eligible recommendation; 2 means invalid input. The JSON output includes eligible and excluded candidates and the rationale for exclusions. For real usage, copy the catalog into an ignored `work/` directory, verify current model access and pricing, and replace all fictional values with workload-specific measurements. Set `approved` only for models permitted to process this task's data; availability and approvals are operator assertions, not live checks. Do not include API keys, endpoint secrets or private evaluation data in the public repository.

The selector requires a minimum success rate (default 0.90), an approved and available model, a sufficient local capability tier (1–3), a sufficient context and output limit, known prices, and an estimated single-attempt cost within the remaining budget. It ranks eligible models by estimated attempt cost divided by measured success rate; ties favor higher success rates. This is a rough proxy assuming comparable attempts, not a guarantee of spend or success. Estimate all input and output tokens including reasoning where billed. Subscription economics, tool fees, latency and nonlinear retries are not modeled; use manual selection or external accounting when token pricing is inappropriate. Reconcile actual spend and remaining budget before any later attempt. The selector makes no network requests and does not execute or enforce any model choice.

For a future execution runtime, consider [LiteLLM](https://docs.litellm.ai/docs/routing) for provider routing and [RouteLLM](https://github.com/lm-sys/RouteLLM) for learned routing only after local benchmarks justify the integration. See [OpenAI model selection](https://developers.openai.com/api/docs/guides/model-selection) for evaluation-led tradeoffs. These are optional references, not dependencies.
