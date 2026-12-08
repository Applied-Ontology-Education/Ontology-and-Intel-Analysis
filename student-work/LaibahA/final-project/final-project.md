### 1. Ontology Artifact
See files intelligence-analysis-ontology.ttl and intelligence-analysis-ontology-with-data.ttl for the completed ontology and the completed ontology with included pre-populated data. 
### 2. Intelligence-Analysis Problem Statement
Intelligence analysts examine intelligence reports that include geospatial information to identify patterns and relationships between events and locations. Geospatial information is not only about one event at one place, it can be about actors, like people or organizations, present at a location, and represent development across locations over time. Connecting this kind of information can help analysts identify relationships between events or actors and location(s) they may be at across time and dates, revealing how reports relate to one another.

However, there are a few different issues an analyst may face trying to connect geospatial information across intelligence reports. For example, different reports might use inconsistent vocabulary when describing the same geographic location, which would make it difficult to recognize that they’re referring to the same place. This gets more complicated as reports may describe the same actors or events at specific locations, but the locations are referenced differently, making it even harder to build connections across individual reports. Date and time add further detail that must be represented to connect reports meaningfully.

An ontology can help address these challenges by clearly defining and creating relationships between the various concepts. My ontology represents intelligence reports, events and actors, and geospatial relationships and information that the reports describe. It supports analysts by identifying reports that describe events in the same geographic area, recognizing different references to the same location, identifying actors associated with locations, and representing relationships between events and actors with locations over time. For example, a report placing an event in Búfalo is connected to New York through Erie County (inferred), even though the report never mentions New York.
### 3. Scope Statement
Some main classes that are modelled are intelligence reports, events, people, organizations, locations, dates, and times. People and organizations are types of actors, and locations, dates, and times are used to describe where and when events or actors are associated with information in the reports. A reported association connects an event or actor with a location, date or time, and the report that states it.

Some main relationships that are represented are reports describing events and/or actors associated with locations at specific dates and times, different terms or descriptions referring to the same location, and geographic relationships between locations. The ontology models relationships like a location being inside another location, like a city in a country, but not a distance between every possible location on the globe. Locations can include cities, counties, states, countries, and other general regions, but not specific addresses or buildings because that would extend beyond the scope of the project.

Some boundaries that describe what is out of scope for my ontology are determining whether reports are factually accurate, drawing analytic conclusions about events or actors' activities, and tracking events and actors' associations with locations in real time. Route calculation, coordinates, and detailed geographic features or information about locations are also out of scope, since the focus is on representing locations referenced in reports and the relevant relationships between them or with events and actors.
### 4. Competency Questions or Intended Analytic Uses
The competency questions that the ontology answers are:

1. Which intelligence reports describe events occurring at the same geographic location? Helps an analyst connect reports covering events that happen in the same place or general region (like one event in a town, and another event in the state the town is in). 

2. Which intelligence reports reference the same location using different names or descriptions? Helps an analyst connect location information across reports in cases with alternative names or descriptions. 

3. Which locations are referenced by different names or descriptions? Helps an analyst see which names in the reports are used to refer to the same place.

4. Which events described in the reports occurred in the same region? Helps an analyst to connect and group which events are occurring in broader regions, like if two events occur in different towns but in the same region. 

5. Which events occurred within a certain geographic location? Helps an analyst find every event inside a named place, even when reports describe it at a more specific level, such as a city within a state.

6. Which people or organizations are associated with a particular location in intelligence reports? Helps an analyst connect what actors appear to be connected to a specific place across reports. 

7. Which locations are certain people or organizations associated with across intelligence reports? Helps an analyst see where an actor appears across reports.

8. What dates and times do reports describe events occurring or actors being associated with certain locations? Helps an analyst build a timeline of when events and actor associations at a location were reported.

The ontology represents information and relationships to connect information across individual intelligence reports, rather than verifying the accuracy of reports or predicting future event or actor associations with locations.
### 5. Modeling Documentation
Classes:

IntelligenceReport: A document used by analysts that contains information about events and actors, and may include metadata such as time, date, and place. 

Event: Something that happens relevant to intelligence analysis, like a meeting or visit. 

Actor: This is the parent class and it covers the entities relevant in an intelligence report. The two subclasses are Person and Organization. They are disjoint classes so nothing can be both. 

Location: A geographic area. There are subclasses City, County, State, Country, and Region, which are all disjoint so nothing can be more than one at once. However, one may be contained within the other, and this situation is handled using isWithin, which I will describe more. 

ReportedAssociation: Ties an actor or event to a location, date or time, and the report that states it. It keeps each claim traceable to its source and keeps "the report says" apart from "it's true."

Date: A calendar day.

Time: A clock time. It's separate from Date because reports might give only one of the two.

Relations:

Two of the main relations that help the most to connect and clarify when many reports refer to the same places, events, and actors are isWithin and hasAlternateName.

isWithin: Used to say one location is inside another, like a city in a county or a county in a state. I made this transitive to reflect how actual geographic containment works, so for example, if a city is in a county and the county is in a state, the city is also in the state.

hasAlternateName: This links two Location individuals that are different names for the same place, like Buffalo and Búfalo. I made it symmetric so the names go both ways, so for example, if Buffalo is an alternate name for Búfalo, then Búfalo is also one for Buffalo. 

I also made occursIn a property chain of occursAt and isWithin, so if an event occurs at a location, it also occurs in every location that location is within, which is what lets a report that only names Búfalo be found by asking about New York.

Modeling decisions:
I wanted to make sure I was keeping the original report separate from what it describes, which is why I made the Event and Actor their own classes instead of treating them like they’re a part of the report. The report is the source of the claims, not what the claims are about. It describes the event and actors, and some additional information like locations, dates, and times, which are represented by my other classes. 
I also used subclasses of Location only to help specify the type of place it is, and used the isWithin relation to handle containment, instead of making them subclasses of each other based on size. This is because, for example, a city is not a kind of state, but a city is a location within a state. So they are related, but not one type of the other. This exploits the power of inference because once the containment links are in the ontology, even if a report doesn’t state that a location is within another, the reasoner can just infer it and offer analysts a valuable connection of information. 
I will additionally include screenshots of relevant queries that demonstrate how my modeling choices answer my competency questions. 

### 6. Sources and Reused Content
GeoNames: I used GeoNames from geonames.org for real places names with their alternate names and IDs. It’s licensed under CC by 4.0. I mainly used it for the data in my test data included file, and I linked back to the relevant page using rdfs:seeAlso. I didn’t import the data since I kept my examples small to demonstrate it more clearly, so I entered the isWithin relationships manually. 

CAMEO event codes: I used CAMEO event codes https://data.gdeltproject.org/documentation/CAMEO.Manual.1.1b3.pdf to reference and label types of events in my test data included file. More specifically, I used codes 042 (Make a visit), 043 (Host a visit), and 046 (Engage in negotiation). I linked the code to the event using rdfs:comment. The ontology does not model CAMEO codes as classes or properties.

Synthetic data: The reports, events, people, organizations, dates, times, and reported associations in the test data are made up. The people and organizations are fictional and labeled that way. Some of the synthetic data was populated with AI. No real intelligence documents or real people are used.

Reused content: No outside ontology is imported or reused. The classes, relations, and definitions are my own. Some of the ideas behind this ontology, such as keeping a report separate from the events and actors it describes, were informed by material from the course readings.
### 7. Analytic Value and Limitations
This ontology helps an analyst connect information across reports, especially helping when reports use alternate names for the same location or describe it at different levels (city vs state). 
It keeps what an intelligence report claims (the event, actors, etc) linked to the intelligence report that claimed it so that there is traceability of where the information is coming from. Inference about the locations can help answer questions with more relevance by bringing up answers that aren’t directly obvious through just a filter. For example, the isWithin relation establishes that Buffalo is in New York, so asking about reports with events in New York would bring up a report that only mentions Buffalo as a location because of this property and the chain that connects an event's location to the places it is within.

However, the ontology is only as helpful as there is data in it. Right now the containment links (isWithin) and alternate names are entered manually, so the ontology is only aware of the relationships between places I added. I also had to manually link the alternative names. Alternate names are separate locations linked together rather than treated as identical, so a query has to include each spelling to find everything. The ontology also assumes that someone has already pulled the events, actors, locations, dates, and times out of the reports and entered them and is unable to populate these fields automatically. A good next step to take this tool to the next level would be to prepopulate it with much more data, such as by importing the GeoNames place hierarchy and alternate names. This would really showcase how helpful this ontology is for connecting geospatial information.
### 8. Evaluation and Validation
In order to test and demonstrate how my ontology answers my competency questions, I ran a series of queries on data I populated my ontology with. My reasoner ran without any errors. I will attach screenshots with descriptions of what competency question they demonstrate. 
