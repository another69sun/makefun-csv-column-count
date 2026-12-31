import os


def field_count(line):
    """Count fields in one line (bytes, without its LF) by the scanner rule.

    A double quote toggles the in-quotes flag, except that a doubled
    double quote while inside quotes is consumed as a literal quote and
    leaves the flag on.  A comma while the flag is off starts a new field.
    """
    fields = 1
    in_quotes = False
    i = 0
    n = len(line)
    while i < n:
        if in_quotes:
            j = line.find(b'"', i)
            if j < 0:
                break
            if j + 1 < n and line[j + 1] == 34:  # doubled quote: literal
                i = j + 2
            else:
                in_quotes = False
                i = j + 1
        else:
            j = line.find(b'"', i)
            if j < 0:
                fields += line.count(b",", i)
                break
            fields += line.count(b",", i, j)
            in_quotes = True
            i = j + 1
    return fields


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(input_dir) if f.endswith(".in"))
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()
    # Lines end at LF only.  The file ends with a trailing LF, so the
    # piece after the final LF is not a line; every other piece is,
    # including empty ones (a final empty line ends in two LFs).
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = "\n".join(str(field_count(line)) for line in lines)
    if lines:
        out += "\n"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as fh:
        fh.write(out.encode("ascii"))


if __name__ == "__main__":
    main()
