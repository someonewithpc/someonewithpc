{
  description = "GitHub profile README";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils, ... }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
      in
      {
        devShells.default = pkgs.mkShell {
          packages = with pkgs; [
            (python3.withPackages (p: [ p.fonttools p.brotli p.uharfbuzz ]))
            fontconfig
            # rsvg-convert, to preview the banners as PNG.
            librsvg
          ];

          # gen-banner.py finds Liberation Mono through fc-match.
          FONTCONFIG_FILE = pkgs.makeFontsConf { fontDirectories = [ pkgs.liberation_ttf ]; };
        };
      }
    );
}
