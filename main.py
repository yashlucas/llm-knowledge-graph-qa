@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix sh:  <http://www.w3.org/ns/shacl#> .
@prefix ex:  <http://www.semanticweb.org/ontologies/flight_ontology#> .

#################################################################
# SHACL Constraints on flight_ontology
#################################################################

### Rule 1: Flight must have a flight number (string)
ex:FlightNumberConstraintShape a sh:NodeShape ;
    sh:targetClass ex:Flight ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:message "Each flight must have a flight number." ;
        sh:select """
            PREFIX ex: <http://www.semanticweb.org/ontologies/flight_ontology#>
            PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
            SELECT ?this WHERE {
                FILTER NOT EXISTS {
                    ?this ex:flightNumber ?num .
                    FILTER(DATATYPE(?num) = xsd:string)
                }
            }
        """ ;
    ] .

### Rule 2: Pilot must be assigned to at least one flight
ex:PilotAssignmentConstraintShape a sh:NodeShape ;
    sh:targetClass ex:Pilot ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:message "Each pilot must be assigned to at least one flight." ;
        sh:select """
            PREFIX ex: <http://www.semanticweb.org/ontologies/flight_ontology#>
            SELECT ?this WHERE {
                FILTER NOT EXISTS {
                    ?flight ex:hasPilot ?this .
                }
            }
        """ ;
    ] .

### Rule 3: ETA must be a valid xsd:dateTime
ex:ETADataTypeConstraintShape a sh:NodeShape ;
    sh:targetClass ex:TimeInstant ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:message "ETA must be a valid xsd:dateTime." ;
        sh:select """
            PREFIX ex: <http://www.semanticweb.org/ontologies/flight_ontology#>
            PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
            SELECT ?this WHERE {
                ?this ex:eta ?eta .
                FILTER (DATATYPE(?eta) != xsd:dateTime)
            }
        """ ;
    ] .

### Rule 4: Origin and destination cities must be different
ex:CityDifferenceConstraintShape a sh:NodeShape ;
    sh:targetClass ex:Flight ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:message "Origin and destination cities must not be the same." ;
        sh:select """
            PREFIX ex: <http://www.semanticweb.org/ontologies/flight_ontology#>
            SELECT ?this WHERE {
                ?this ex:hasOriginCity ?origin .
                ?this ex:hasDestinationCity ?dest .
                FILTER(?origin = ?dest)
            }
        """ ;
    ] .

### Rule 5: Ground speed must be non-negative (on FlightEvent)
ex:GroundSpeedConstraintShape a sh:NodeShape ;
    sh:targetClass ex:FlightEvent ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:message "Ground speed must be a non-negative value." ;
        sh:select """
            PREFIX ex: <http://www.semanticweb.org/ontologies/flight_ontology#>
            PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
            SELECT ?this WHERE {
                ?this ex:gspeed ?speed .
                FILTER(xsd:float(?speed) < 0)
            }
        """ ;
    ] .

### Rule 6: Callsign IRI must start with 3 uppercase letters and total length 6–7
ex:CallsignPatternConstraintShape a sh:NodeShape ;
    sh:targetClass ex:Flight ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:message "Callsign must start with 3 uppercase letters and be 6–7 characters long." ;
        sh:select """
            PREFIX ex: <http://www.semanticweb.org/ontologies/flight_ontology#>
            SELECT ?this WHERE {
                ?this ex:hasCallsign ?iri .
                BIND(REPLACE(STR(?iri), "^.*/", "") AS ?code)
                FILTER NOT EXISTS {
                    FILTER(REGEX(?code, "^[A-Z]{3}"))
                }
            }
        """ ;
    ] .

### Rule 7: Each flight must have exactly one flight attendant
ex:FlightAttendantCardinalityConstraintShape a sh:NodeShape ;
    sh:targetClass ex:Flight ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:message "Each flight must have exactly one flight attendant." ;
        sh:select """
            PREFIX ex: <http://www.semanticweb.org/ontologies/flight_ontology#>
            SELECT ?this WHERE {
                {
                    SELECT ?this (COUNT(?fa) AS ?count) WHERE {
                        ?this ex:hasFlightAttendant ?fa .
                    } GROUP BY ?this
                    HAVING (?count != 1)
                }
            }
        """ ;
    ] .

### Rule 8: Flight must use a runway
ex:RunwayAssignmentConstraintShape a sh:NodeShape ;
    sh:targetClass ex:Flight ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:message "Each flight must use a runway." ;
        sh:select """
            PREFIX ex: <http://www.semanticweb.org/ontologies/flight_ontology#>
            SELECT ?this WHERE {
                FILTER NOT EXISTS {
                    ?this ex:hasRunway ?r .
                }
            }
        """ ;
    ] .

### Rule 9: ETA must be a future time
ex:ETAFutureConstraintShape a sh:NodeShape ;
    sh:targetClass ex:TimeInstant ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:message "ETA must be a future time." ;
        sh:select """
            PREFIX ex: <http://www.semanticweb.org/ontologies/flight_ontology#>
            SELECT ?this WHERE {
                ?this ex:eta ?eta .
                BIND(NOW() AS ?now)
                FILTER(?eta >= ?now)
            }
        """ ;
    ] .

### Rule 10: Person cannot be both pilot and flight attendant
ex:PilotNotFlightAttendantConstraintShape a sh:NodeShape ;
    sh:targetClass ex:Flight ;
    sh:sparql [
        a sh:SPARQLConstraint ;
        sh:message "A person cannot be both the pilot and the flight attendant on the same flight." ;
        sh:select """
            PREFIX ex: <http://www.semanticweb.org/ontologies/flight_ontology#>
            SELECT ?this WHERE {
                ?this ex:hasPilot ?person .
                ?this ex:hasFlightAttendant ?person .
            }
        """ ;
    ] .
### Rule 11: Ground speed must be non-negative.
ex:GroundSpeedShape a sh:NodeShape ;
    sh:targetClass ex:FlightEvent ;
    sh:property [
        sh:path ex:gspeed ;
        sh:datatype xsd:int ;
        sh:minInclusive 0 ;
        sh:message "Ground speed must be non-negative." ;
    ] .