# BELIAS-Dalamud-Plugins

BELIAS SIGNATURE – Dalamud Plugin Repository

Public **distribution channel** for approved binaries only. Plugin implementation source is not hosted here.

## Repository URL

`https://raw.githubusercontent.com/mikekarnowski87-sketch/BELIAS-Dalamud-Plugins/main/pluginmaster.json`

Add this URL in Dalamud: /xlsettings → Experimental → Custom Plugin Repositories.

## Status

ANIMORPH SIGNATURE V0.2.0.3 (R2B1) is available as an explicitly experimental test build. 39 C# tests, seven package-tool tests, compilation and package integrity checks passed. R1 live preview and R2A operation were confirmed by the owner. R2B1 adds read-only resource diagnostics and detached appearance metadata. It does not allocate or render a separate character. Runtime validation is pending; this is not a stable release.

## Release policy

- Keep application source and build credentials private. Never publish source archives, tokens, private keys or debugging symbols here.
- Use the actual DalamudPackager output (`latest.zip`), not a developer source ZIP.
- Store approved packages in `releases/<InternalName>/<AssemblyVersion>/latest.zip` with a separate `latest.zip.sha256` containing the lowercase hex digest.
- Include the generated manifest and plugin DLL at the root of the ZIP.
- Maintain version-specific download URLs and keep previous approved packages unchanged.
- Verify build, tests, and in-game behavior separately. The repository checks verify package structure, hash and manifest consistency; they are not a runtime test or a code signature.
- Prepare and verify builds privately; publish only with owner approval. Experimental test builds are labeled explicitly. No auto-publication.
- ANIMORPH's stable internal name is `Animorph`. Preserve it across updates.
- V0.2.0.3 is an experimental online test build; V0.2.0.1 and V0.2.0.2 packages remain archived. Stable release remains gated on in-game validation.
- Compilation runs in the separate private source repository. This repository only distributes and validates approved binaries.

Custom repository reference: https://dalamud.dev/plugin-publishing/custom-repositories/

Third-party plugins are not officially authorized by Square Enix. Use at your own risk.
