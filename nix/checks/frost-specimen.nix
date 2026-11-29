# Fails while skills/frost/assets/specimen.css is stale: the specimens
# would show a Frost that no longer matches its stylesheets. Regenerate
# with the command in specimen.src.css.
{ pkgs, flake, ... }:
pkgs.runCommand "frost-specimen-check"
  {
    nativeBuildInputs = [ pkgs.tailwindcss_4 ];
  }
  ''
    cd ${flake}/skills/frost/assets
    tailwindcss --input specimen.src.css --output "$TMPDIR/specimen.css" --minify
    diff -q "$TMPDIR/specimen.css" specimen.css
    touch $out
  ''
