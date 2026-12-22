import sys
import gzip


def mainfunct(inputfile: str, fasta: str, gz: str) -> None:
    line_count = 0
    line_ckpt = 0
    line_id = 1
    gzip_input_opener = (
        gzip.open(inputfile, "rt", encoding="utf-8")
        if inputfile.endswith(".gz")
        else open(inputfile, "r", encoding="utf-8")
    )
    if gz == "1":
        outputfileformat = f"{fasta}.gz"
        outputfileeditor = (
            gzip.open(outputfileformat, "wt", encoding="utf-8")
        )
    else:
        outputfileformat = fasta
        outputfileeditor = (
            open(outputfileformat, "w", encoding="utf-8")
        )
    with gzip_input_opener as fastq, outputfileeditor as outfile:
        for line in fastq:
            line_count += 1
            if line_id == 4:
                line_id = 1
            elif line_id == 3:
                line_id += 1
            elif line_id == 2:
                line_id += 1
                fasta_line = line if line.endswith("\n") else f"{line}\n"
                outfile.write(fasta_line)
            else:
                if not line.startswith("@"):
                    print("Are you sure this is a FASTA file?")
                else:
                    fasta_header = ">" + line[1:]
                    line_id += 1
                    outfile.write(fasta_header)
                    
    print("FASTQ to FASTA success!\n\nProcessed lines: ", line_count)

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Type in this format: py <fastqfile>.gz <fastafile> <gz: 0 or 1>")
        sys.exit(1)
    mainfunct(sys.argv[1], sys.argv[2], sys.argv[3])