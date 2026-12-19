2. Intelligence-Analysis Problem Statement 

This ontology is used to cover the aviation domain. It works by creating a space that introduces entities such as pilots, aircraft, and flight operations to create a consistent, interoperable space for the documentation of flight related activity. By creating a standard for how to document flights, it becomes easier to represent massive amounts of data, similar to ATC where a continuous flow of data is must be monitored to ensure safety.  

 

3. Scope Statement  

What the ontology is aimed at representing is specific flight data, such as where a flight went, who operated the aircraft, what conditions the aircraft operated under, and the fuel it used.  

What the ontology does not aim to represent is maintenance logs, or in-depth details about an airport. Since the ontology is simply aiming to represent flight data, it deliberately avoids representing maintenance because it is not necessary for information. Since all flights are required to operate under airworthy safety conditions, adding maintenance records will be redundant because it is assumed all aircraft are safe to fly anyway. For these same reasons, the ontology also does not aim to represent in-depth details about an airport. Since our goal is to model details about flights, adding details about airports further than departure and arrival information will not significantly contribute to flight documentation. 

 

4. Competency Questions or Intended Analytic Uses 

Where did a specific flight depart from and arrive at? 

What type of fuel does a specific aircraft use? 

Which aircraft has a pilot flown in their career? 

 

5. Modeling Documentation  

There are many classes, but the most are aircraft and airports 

The 'aircraft' class is defined as "a vehicle with engines used to fly through the air." and used to identify what type of aircraft is being flown. Depending on the type of aircraft, there may be multiple engines or one singular engine, as well as the ability to land on a solid surface or liquid surface.  

The 'airport' class is defined as "a hub for activities for aircraft such as arrival and departure." Which categorizes different airports by different disjointed subclasses, airportClassB and airportClassC. 

Two examples of important relations are operatesAircaft and performsCrossCountryFlight 

OperatesAircraft is defined as "'operates aircraft' is used to connect an aircraft to the pilot that is in control." Which also has the inverse relation 'hasPilot' defined as "'has pilot' indicates that an aircraft has a particular person controlling it". An example of how this can be used is by connecting a person to an aircraft to identify that they are the pilot of the aircraft 

PerformsCrossCountryFlight is defined as "'performs cross country flight' connects an aircraft to the cross country flight it is performing". This can be used to relate an individual flight to its pilot.   

Two important axioms that I chose to use are that every flight must have some flight rules, and that every flight must also have some weather conditions.  

An important modeling decision that I made was to separate an aircraft from a flight. 'Aircraft' is used to point to the physical object that is performing a flight, but it is not the flight itself. By doing this, the ontology does not have to assert that every aircraft must be on flight.  


 
6. Sources and Reused Content  

The definitions used in my ontology take large inspiration from the FAA, more specifically § 61.51. (https://www.ecfr.gov/current/title-14/chapter-I/subchapter-D/part-61/subpart-A/section-61.51)  and the Pilot/Controller Glossary (https://www.faa.gov/air_traffic/publications/atpubs/pcg_html/index.html).  

 I also collaborated with friends that are students at different flight schools to make important modeling decisions, as well as creating a hierarchy that encompasses flight data without introducing unnecessary information.  

 

7. Analytic Value and Limitations  

This ontology can support intelligence analysis by providing a database with standardized information about flights. Documenting pilots, aircraft, and flight operations using this ontology can prove to be useful by serving as a way of organizing large amounts of data that can be queried at any time. 

A limitation to this ontology is that there is no ability to describe events that happen during a flight in higher detail. For example, knowing that the pilot in command went unconscious during a flight would be very useful information, but by the current state of the ontology, it is not possible to describe that.  

This ontology also relies on a few assumptions. Some of these assumptions are that weather conditions will not change during flights, there will be no mechanical errors during the flight, and all pilots are qualified to fly each type of aircraft.  

The most important additional development to make this ontology more complete would be adding a way to describe specific dates and times. By adding more specific measures, the ontology will be able to differentiate multiple instances of the same flight. For example, if all the conditions are the same for a flight from Buffalo to Detroit, on 2 different dates, the current ontology would not be able to tell them apart. By adding dates and times, the ontology would have a greater ability to differentiate aircraft activities with the same conditions that happen at different times.  

 

 

 
