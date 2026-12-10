This is an RPM spec file for the Kew music player.

## Why did I make this?
Right now, the spec file in the Kew repo is not maintained. I wanted to experiment with creating a spec file for the project.

## How to use the spec file
Here is how to use this spec file on Fedora Linux.

1. Make sure you have all of the build reqiurements listed in the Kew repository.

   - Install the build dependencies for Kew. They can be found in the Kew git repository [here](https://codeberg.org/ravachol/kew/src/branch/main/docs/MANUAL-INSTALL-INSTRUCTIONS.md).

   - Install rpmbuild
```bash
sudo dnf install rpmbuild
```

2. Download the spec file from this git repo by downloading it directly or cloning the repo.
```bash
git clone https://github.com/PlainKetchup244/kewspec.git
```

3. Download the source code in '.tar.gz' format from the Kew git repository and put it in '~/rpmbuild/SOURCES'.

4. Build the the rpm package with rpm build.
```bash
rpmbuild -ba /path/to/kew.spec
```

5. Install the outputted rpm package file.
```bash
sudo dnf install /path/to/kew.rpm
```
The package should be in '~/rpmbuild/RPMS/' by default.

## Links
You can find the Kew git repository [here](https://codeberg.org/ravachol/kew).
