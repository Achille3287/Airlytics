from owlready2 import get_ontology

class OntologyManager:
    """
    Classe per gestire l'ontologia della qualità dell'aria.
    """
    def __init__(self, ontology_path):
        """
        Inizializza l'ontologia.
        Args:
            ontology_path (str): Percorso del file OWL dell'ontologia.
        """
        self.ontology = get_ontology(ontology_path).load()

    def get_classes(self):
        """
        Ottieni tutte le classi definite nell'ontologia.
        Returns:
            list: Elenco delle classi.
        """
        return [cls.name for cls in self.ontology.classes()]

    def get_individuals(self, class_name):
        """
        Ottieni tutte le istanze di una determinata classe.
        Args:
            class_name (str): Nome della classe.
        Returns:
            list: Elenco delle istanze della classe.
        """
        for cls in self.ontology.classes():
            if cls.name == class_name:
                return [individual.name for individual in cls.instances()]
        return []

    def query_sparql(self, query):
        """
        Esegui una query SPARQL sull'ontologia.
        Args:
            query (str): Query SPARQL.
        Returns:
            list: Risultati della query.
        """
        results = self.ontology.sparql(query)
        return results

    def municipalities_exceeding_limit(self, pollutant):
        """
        Genera un report dei comuni che superano il limite per un dato inquinante.

        Args:
            pollutant (str): Nome dell'inquinante, ad esempio "PM10".

        Returns:
            list: Elenco dei comuni che superano il limite previsto.
        """
        query = f"""
        PREFIX air: <http://www.example.com/air_quality#>
        SELECT ?comune WHERE {{
            ?misurazione air:riguarda air:{pollutant} ;
                         air:valore ?valore ;
                         air:effettuataIn ?stazione .
            ?stazione air:localizzataIn ?comune .
            ?regione air:haLimiteRegionale ?limite .
            ?limite air:limitePer air:{pollutant} ;
                    air:valoreLimite ?limiteValore .
            FILTER(?valore > ?limiteValore)
        }}
        """
        return self.query_sparql(query)

    def regional_limits(self, region):
        """
        Restituisce i limiti di legge definiti per una regione.

        Args:
            region (str): Nome della regione, ad esempio "Puglia".

        Returns:
            list: Coppie inquinante/valore del limite.
        """
        query = f"""
        PREFIX air: <http://www.example.com/air_quality#>
        SELECT ?inquinante ?valore WHERE {{
            air:{region} air:haLimiteRegionale ?limite .
            ?limite air:limitePer ?inquinante ;
                    air:valoreLimite ?valore .
        }}
        """
        return self.query_sparql(query)
