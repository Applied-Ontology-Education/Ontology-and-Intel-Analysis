# DBO: An Ontology of Relational Databases

This branch contains DBO, a provisional ontology of relational databases, a hands-off Protege-free pipeline for maintaining DBO, and sample files demonstrating the modeling of a relational database schema with DBO.

DBO is aligned with BFO and COB, and it is designed to adhere to IAO's modeling decisions on information artifacts and data values.

## Main DBO files

- `dbo.owl` The main product.
- `src/ontology/dbo-edit.tsv` A ROBOT template where DBO terms live for the purpose of editing.
- `src/ontology/imports` Text file inputs and MIREOT output modules with terms from COB, IAO, and OBI.
- `src/ontology/dbo-external.owl` Combined import modules.

To create or edit DBO terms, edit `src/ontology/dbo-edit.tsv` as desired, save it, and then run `make dbo.owl` in the command line to update the product file.

## Sample use-case files

- `sample_data/` A set of CSVs (provenance below) containing statistics on international military capabilities and spending, intended to replicate relations in a database.
- `src/scripts/create_db_individuals.py` An ETL script that creates individuals using DBO design patterns based off of CSVs in provided file.
- `mil_stat_db.csv` A ROBOT template with individuals from the CSVs in `sample_data/`.
- `mil_stat_db.owl` An OWL file created from the template.

To recreate `mil_stat_db.csv`, run `make mil_stat_db.csv` in the command line.

### Data provenance

All CSVs in `sample_data/` come from Our World In Data, licensed under CC-BY.

- `armed-forces-personnel.csv`: [OWID Armed forces personnel](https://ourworldindata.org/grapher/armed-forces-personnel?tab=table&time=latest)
- `biological-weapons.csv`: [OWID Current biological weapons activity](https://ourworldindata.org/grapher/biological-weapons?tab=table)
- `chemical-weapons.csv`: [OWID Current chemical weapons activity](https://ourworldindata.org/grapher/chemical-weapons?tab=table)
- `spending_by_gdp.csv`: [OWID Military spending as a share of GDP](https://ourworldindata.org/grapher/military-spending-as-a-share-of-gdp-gmsd?tab=table&time=latest)
