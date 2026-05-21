{
  description = "Nix Development";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/master";

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem
      (system:
      let
        pkgs = import nixpkgs { inherit system; };
        python = pkgs.python314;
        pythonPackages = python.pkgs;
      in
      {
        devShells.default = pkgs.mkShell {
          nativeBuildInputs = with pkgs; [ bashInteractive just ];
          buildInputs = with pythonPackages; [
            pip
            ruff
            pytest
            pytest-cov
            faker
            mypy
          ];
          src = null;
          shellHook = ''
            export PYTHONPATH="$PWD/src''${PYTHONPATH:+:}$PYTHONPATH"
          '';
        };
      });
}

