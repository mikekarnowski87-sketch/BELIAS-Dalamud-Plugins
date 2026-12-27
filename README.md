# BELIAS-Dalamud-Plugins

BELIAS SIGNATURE – Dalamud Plugin Repository

Public **distribution channel** for approved binaries only. Plugin implementation source is not hosted here.

## Repository URL

`https://raw.githubusercontent.com/mikekarnowski87-sketch/BELIAS-Dalamud-Plugins/main/pluginmaster.json`

Add this URL in Dalamud: /xlsettings → Experimental → Custom Plugin Repositories.

## Status

ANIMORPH SIGNATURE V0.2.0.2 (R2A) is available as an explicitly experimental test build. 24 C# tests, seven package-tool tests, compilation and package integrity checks passed. R1 installation, embedded native rendering and live rotation were confirmed by the owner. R2A adds opt-in shared-preview camera controls; in-game camera validation is pending. This is not a stable release.

## Release policy

- Keep application source and build credentials private. Never publish source archives, tokens, private keys or debugging symbols here.
- Use the actual DalamudPackager output (`latest.zip`), not a developer source ZIP.
- Store approved packages in `releases/<InternalName>/<AssemblyVersion>/latest.zip` with a separate `latest.zip.sha256` containing the lowercase hex digest.
- Include the generated manifest and plugin DLL at the root of the ZIP.
- Maintain version-specific download URLs and keep previous approved packages unchanged.
- Verify build, tests, and in-game behavior separately. The repository checks verify package structure, hash and manifest consistency; they are not a runtime test or a code signature.
- Prepare and verify builds privately; publish only with owner approval. Experimental test builds are labeled explicitly. No auto-publication.
- ANIMORPH's stable internal name is `Animorph`. Preserve it across updates.
- V0.2.0.2 is an experimental online test build; the V0.2.0.1 package remains archived. Stable release remains gated on in-game validation.
- A private source repository/CI build environment is still needed for automated compilation. This repository does not build the plugin.

Custom repository reference: https://dalamud.dev/plugin-publishing/custom-repositories/

Third-party plugins are not officially authorized by Square Enix. Use at your own risk.
