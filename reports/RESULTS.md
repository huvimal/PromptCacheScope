# PromptCacheScope — measured local run

Context-scoped exact response cache with fake clock. Tenant/scope must be trusted caller metadata; cache keys do not authenticate users or grant authorization.

## Results

```json
{
  "context_cases": [
    {
      "changed_field": "tenant",
      "hit": false
    },
    {
      "changed_field": "model_revision",
      "hit": false
    },
    {
      "changed_field": "policy_revision",
      "hit": false
    },
    {
      "changed_field": "scope",
      "hit": false
    }
  ],
  "checks": [
    "Within-TTL exact context hits",
    "TTL expiry inclusive boundary misses"
  ],
  "scope": "Context-scoped exact response cache with fake clock. Tenant/scope must be trusted caller metadata; cache keys do not authenticate users or grant authorization."
}
```

Local experiment assertions passed. This does not establish production readiness or performance on real customer data. Source fingerprints and dependency versions are in results.json.
