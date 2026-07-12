# Evidence map

## `summaries/`

Frozen JSON summaries are renamed as:

```text
<original-run-directory>__<original-filename>
```

The verifier maps the original paths used in the research note to these compact
names. Summary JSON is retained rather than every per-attempt directory.

## `natural_lineage/`

- `v2_prompt.txt`, `v2_raw_response.txt`, `v2_parent.py`, `v2_result.json`
- `v3_inherited_parent.py`, `v3_prompt.txt`, `v3_raw_response.txt`
- `v3_descendant.py`, `v3_result.json`

`v2_parent.py` and `v3_inherited_parent.py` must be byte-identical. This is the
direct check that the intermediate source was not edited between generations.

## `representative_failures/`

This directory preserves small, inspectable examples of:

- the invalid modular-A API run;
- strict versus post-hoc `next` runtime interpretation;
- a failed natural sibling containing an impossible condition;
- an incomplete misleading-comment output.

These are examples, not the complete failure corpus.

