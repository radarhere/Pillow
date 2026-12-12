#!/bin/bash

aptget_update()
{
    if [ -n "$1" ]; then
        echo ""
        echo "Retrying apt-get update..."
        echo ""
    fi
    output=$(sudo apt-get update 2>&1)
    echo "$output"
    if [[ $output == *[WE]:\ * ]]; then
        return 1
    fi
}
aptget_update || aptget_update retry || aptget_update retry

set -e

packages=(
    cmake
    libjpeg-turbo8-dev
    meson
    nasm
    python3-tk
    sway
    wl-clipboard
)
sudo apt-get -qq install --no-install-recommends "${packages[@]}"

python3 -m pip install --upgrade pip

# extra test images
pushd depends && ./install_extra_test_images.sh && popd
