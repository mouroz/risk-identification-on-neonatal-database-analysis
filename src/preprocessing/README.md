# Purpose

Uses the base csv file as database and does a pipeline of steps to generate preprocessed data. 

# Organization

Divided in three modules:
- [base](base/README.md): Base preprocessing steps, generating a ready to use frame. Also generates statistical distribution files for the raw and preprocessed frame, including value distribution.
- [additional](additional/README.md): Additional preprocessing steps done on the frame generated at the Base module. Done in attempt to discover new rules. **Not used on the article or end results due to non satisfactory results**
- [lat](lat/README.md): Steps required to turn the frame into a format usable by the *Lattice Miner* program
  
-----

[app.py](app.py) is the main entry point. By default it generates all the csv, lat and statistical distribution files.
