from gen_lattice_slf import *

if __name__ == '__main__':
    import sys
    if len(sys.argv) != 3:
        print("Usage: python csv_to_slf.py input.csv output.slf")
        sys.exit(1)
    csv_to_slf(sys.argv[1], sys.argv[2])
