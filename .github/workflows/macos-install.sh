#!/bin/bash

set -e

brew bundle --file=.github/workflows/Brewfile

# extra test images
pushd depends && ./install_extra_test_images.sh && popd
