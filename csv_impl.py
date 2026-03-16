"""CSV Parser — RFC 4180 compliant with quoting."""
def parse(text, delimiter=','):
    rows = []; row = []; field = []; in_quotes = False; i = 0
    while i < len(text):
        c = text[i]
        if in_quotes:
            if c == '"' and i+1 < len(text) and text[i+1] == '"':
                field.append('"'); i += 2; continue
            elif c == '"': in_quotes = False
            else: field.append(c)
        else:
            if c == '"': in_quotes = True
            elif c == delimiter:
                row.append(''.join(field)); field = []
            elif c == '\n' or (c == '\r' and i+1 < len(text) and text[i+1] == '\n'):
                row.append(''.join(field)); rows.append(row); row = []; field = []
                if c == '\r': i += 1
            else: field.append(c)
        i += 1
    if field or row: row.append(''.join(field)); rows.append(row)
    return rows

def serialize(rows, delimiter=','):
    lines = []
    for row in rows:
        fields = []
        for f in row:
            if delimiter in str(f) or '"' in str(f) or '\n' in str(f):
                fields.append('"' + str(f).replace('"', '""') + '"')
            else: fields.append(str(f))
        lines.append(delimiter.join(fields))
    return '\n'.join(lines)

if __name__ == "__main__":
    csv_text = 'name,age,city\n"Smith, John",30,"New York"\nJane,25,Boston'
    rows = parse(csv_text)
    assert rows[0] == ['name', 'age', 'city']
    assert rows[1] == ['Smith, John', '30', 'New York']
    assert rows[2] == ['Jane', '25', 'Boston']
    roundtrip = parse(serialize(rows))
    assert roundtrip == rows
    print(f"Parsed {len(rows)} rows")
    for r in rows: print(f"  {r}")
    print("All tests passed!")
