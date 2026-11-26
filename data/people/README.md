# People game sources

laureates.json contains 47 selected biographies based on the Nobel Prize API. The English names, birthplace and continent, year of birth, prize discipline, prize year and prize share are drawn from https://api.nobelprize.org/2.1/laureates. Each record links to the laureate's Nobel Prize facts page. The first three clue phrases were written for this game. Official data terms and attribution: https://www.nobelprize.org/about/terms-of-use-for-api-nobelprize-org-and-data-nobelprize-org/.

The original sixteen profiles and twelve ruler profiles link to their individual Encyclopaedia Britannica biographies. Category is a gameplay classification; a person can be known for work in more than one field.
figures.json adds 130 historical and cultural figures. Each profile has five biographical or thematic clues followed by birthplace and era clues. Category and person are drawn randomly from the remaining deck.

The expanded roster uses [Pantheon’s July 2025 public data](https://storage.googleapis.com/pantheon-public-data/person_2025_update.csv.bz2), in descending Historical Popularity Index order. The selection requires biographies in at least 50 Wikipedia language editions, usable birthplace and birth year, and an individual in a supported occupation. A cap of 140 additions per category keeps a single occupation group from dominating. This measures multilingual biographical coverage; recognition varies across audiences. Birth years for ancient figures are conventional estimates. Related subject clues come from the [DBpedia](https://dbpedia.org/) subject categories for the linked English Wikipedia articles. Subject categories are broad associations. The game ships a local snapshot.

Word definitions include glosses from Princeton WordNet 3.0, with editorial additions. See public/licenses/wordnet.txt.
