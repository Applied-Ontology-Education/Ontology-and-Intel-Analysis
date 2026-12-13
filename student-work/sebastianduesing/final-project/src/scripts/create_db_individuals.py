import argparse
import csv
import os


def csv2dict(input):
    """
    Make a dict from a CSV with an ontology ID column
    """
    with open(input, "r", encoding="UTF-8") as f:
        reader = csv.DictReader(f)
        output = {}
        index = 0
        for row in reader:
            if "ID" in row:
                id = row["ID"].strip()
                output[id] = row
            else:
                output[index] = row
                index += 1
        return output


def dict2csv(input, output):
    """
    Make a CSV from a dict with an ontology ID column
    """
    indices = [i for i in input]
    fieldnames = [i for i in input[indices[0]]]
    indices = sorted(indices)
    with open(output, "w", newline="\n", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for index in indices:
            writer.writerow(input[index])
    print(f"Wrote {output}")


def get_data_from_relations(template, dir, index, dbname, ns, te):
    """
    Iterate over dir, creating individuals for relations and their attributes
    """
    for file in os.listdir(dir):
        if file.endswith(".csv"):
            relname = os.path.splitext(file)[0]
            relname_nice = relname.replace("_", " ").replace("-", " ") + " relation"
            template[index] = {
                "ontology ID": f"{ns}:{index:07d}",
                "entity type": "relation",
                "label": f"{relname_nice}",
                "alternative label": f"{relname}",
                "definition": f"A instance of relation that is named {relname} and is part of the {dbname}.",
                "term editor": f"{te}",
                "part of": f"{dbname}", 
            }
            index += 1
            rel = csv2dict(os.path.join(dir, file))
            attrs = rel[0].keys()
            for attr in attrs:
                attrname_nice = f"Attribute in {relname_nice} named '{attr}'"
                template[index] = {
                    "ontology ID": f"{ns}:{index:07d}",
                    "entity type": "attribute",
                    "label": f"{attrname_nice}",
                    "alternative label": f"{attr}",
                    "definition": f"A instance of attribute that is named {attr} and is part of the {relname_nice}.",
                    "term editor": f"{te}",
                    "part of": f"{relname_nice}", 
                }
                index += 1
            
    
def main():
    parser = argparse.ArgumentParser(
        prog="Database Individual Builder",
        description="Create a ROBOT template of owl:individuals from CSVs"
    )
    parser.add_argument("directory")
    parser.add_argument("dbname")
    parser.add_argument("-n", "--namespace")
    parser.add_argument("-t", "--term-editor")
    parser.add_argument("-o", "--output")
    parser.add_argument("-s", "--short-dbname")
    args = parser.parse_args()
    if not os.path.isdir(args.directory):
        raise argparse.ArgumentError("Specify a directory containing CSVs")
    output = args.output if args.output else "db_template.csv"
    template = {}
    template[0] = {
        "ontology ID": "ID",
        "entity type": "TYPE",
        "label": "AL rdfs:label@en",
        "alternative label": "A alternative label",
        "definition": "AL definition@en",
        "term editor": "A term editor SPLIT=|",
        "part of": "I 'part of' SPLIT=|",
    }
    ns = args.namespace if args.namespace else "DB"
    te = args.term_editor if args.term_editor else ""
    sdbn = args.short_dbname if args.short_dbname else ""
    index = 1
    template[1] = {
        "ontology ID": f"{ns}:{index:07d}",
        "entity type": "relational database",
        "label": f"{args.dbname}",
        "alternative label": f"{sdbn}",
        "definition": "An instance of a relational database.",
        "term editor": f"{te}",
        "part of": "", 
    }
    index += 1
    get_data_from_relations(template, args.directory, index, args.dbname, ns, te)
    dict2csv(template, output)
    


if __name__ == "__main__":
    main()
