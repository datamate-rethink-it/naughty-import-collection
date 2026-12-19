# Contributing

A file that broke your importer is welcome here, and so is one you expect to break
others. There are two ways in.

## Report it (no Git needed)

Open an issue with the form **Report a naughty file**. Say what is in the file and what
goes wrong, and attach a file with made-up content or describe how to make one. We
rebuild it, usually in `build.py`, and add it with its description.

An attachment is public the moment the issue is sent. If the problem only shows in a
real file, describe it without the file.

## Send a pull request

1. Add the file to the folder of its format. Build it in `build.py` if a script can write
   it; otherwise name the program that wrote it in the source.
2. Describe it in the folder's `cases.json`:
   - `file`: its name.
   - `problem`: what makes it tricky, and how a reader goes wrong with it.
   - `observation`: what is really in it, cell by cell where it matters. Not what an
     importer should do with it: that is the rule of each program.
   - `source`: who made it and under which license.
3. Run `python build.py readme` and `python build.py check`.

Every pull request is reviewed before it is merged.

## What does not go in

- **Real data**, not even a cleaned copy. Rebuild the problem with made-up content.
- **Macros or executable content**, such as `.xlsm` files with a VBA project.
- **Files larger than the problem needs.** One problem, as few rows as it takes. A file in
  `hostile/` may unpack to much more, but stays small on disk.
- **A file under a license that forbids copying it into test suites.** Files of this
  collection are CC0; a file taken from elsewhere keeps its license and says so.
