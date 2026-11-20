# 🔌 Immich compatibility

Which Immich releases InkFrame has been checked against. A row is "tested" only when someone ran the renderer against that release and recorded it here. Everything else is unknown, and nothing in CI pins an Immich version: the tests use a stand-in Immich server, which proves the renderer's logic, not Immich's current API.

## Matrix

| Immich release | Status | Evidence | Reported by | Date |
|---|---|---|---|---|
| Author's server | Works, release not recorded | Running renderer | Author | not recorded |
| Any other release | Unknown | None | | |

Add a row per report. Status values: `works`, `works with caveats` (say what), `broken` (say what), `unknown`.

## Record the version you tested

Ask your server which release it is, then note the date:

```bash
curl -s -H "x-api-key: $IMMICH_API_KEY" "$IMMICH_URL/api/server/version"
```

Immich answers `{"major":..,"minor":..,"patch":..}`. Confirm the endpoint on your release before relying on it. The calls the renderer makes are listed in [How it works](how-it-works.md#what-the-renderer-asks-immich); a release is compatible when each still answers with the fields the renderer reads.

A quick check on a new release: run the renderer, call `GET /status` with the token, then `/next?now=1` and confirm the picture and the `on_panel` field behave as in [Setup](setup.md#7-check-that-a-photo-reaches-the-glass). Then open an [issue](https://github.com/CaputoDavide93/InkFrame-Immich/issues) or pull request adding a row: Immich release, renderer release, what you ran, the result.

## Not done yet

A CI smoke test against pinned Immich containers would turn this table from reports into evidence. It does not exist.
