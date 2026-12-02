# Local verification and RK3326 release

Run `scripts/verify-local` with mise and Python 3. It checks the RK3326
configuration, shell syntax, patch syntax and Docker build recipe in a clean
checkout. Run it on each selected head. After pushing the candidate, publish
its receipt with `scripts/verify-local --publish-to e0da/rocknix --branch BRANCH`.

Use a Linux build host with Docker and sufficient storage for the image.
Run `make docker-image-build`, then `make docker-RK3326`. Test the resulting
image on the intended device before publishing it. The lightweight receipt
covers source checks. The image build and device checks qualify releases.
