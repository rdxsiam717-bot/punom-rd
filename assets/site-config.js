// Punom central site configuration. This is the ONE place to change the public base URL.
// Later custom domain step: set baseUrl to the new domain with no trailing slash.
// Example shape: "https://punom.example" using your real domain once it is connected.
// Then run: python3 tools/apply_base_url.py
// Then push the snapshot. Runtime pages also read this value on every load.
window.PUNOM_CONFIG = {
  baseUrl: "https://hriduan-workspace.github.io/punom-rd",
  siteName: "Punom Research And Development Ventures"
};
