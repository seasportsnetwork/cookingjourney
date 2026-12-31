#!/bin/bash
# Builds an UNSIGNED CookingJourney.ipa for SideStore / LiveContainer / Feather to sign.
# Run on the Mac mini from this folder:  ./build_ipa.sh
set -euo pipefail
cd "$(dirname "$0")"
rm -rf build CookingJourney.ipa
VERSION="${VERSION:-1.0.0}"
BUILD="${VERSION##*.}"
xcodebuild -quiet -project CookingJourney.xcodeproj -target CookingJourney -configuration Release \
  -sdk iphoneos SYMROOT="$PWD/build" \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY="" \
  MARKETING_VERSION="$VERSION" CURRENT_PROJECT_VERSION="$BUILD" build
mkdir -p build/Payload
cp -R build/Release-iphoneos/CookingJourney.app build/Payload/
(cd build && zip -qry ../CookingJourney.ipa Payload)
echo "✅ Built $(pwd)/CookingJourney.ipa"
