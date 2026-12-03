# Brief: Google Maps reviews for Zurich student residences

Follow recipe_gmaps.md for each residence in your batch file (fields: id, name, operator, address).
Read munich_examples.json to see how the finished "rating" and "rev" fields look for Munich; match that tone (short English
phrases, paraphrased - never copy whole review sentences; translate German reviews).

For EACH residence write one JSON object:
- id: copy from input
- listing: the Google listing name and its category, or null if there is no own listing
- maps_url: the place URL (or null)
- rating: "4.6 ★ (9)" format, or "No Google listing"
- rev: { "good": [3-5 short phrases on what reviewers liked],
         "bad": [2-5 short phrases on complaints],
         "basis": e.g. "all 4 written reviews (of 9 ratings), newest about a year ago." or
                  "40 written reviews read (of 116 ratings), newest 2 weeks ago." or
                  "no written reviews, only 3 star ratings." or "no listing for the house itself, so no reviews." }
  Put recurring themes first; mention concrete things (noise, kitchen cleanliness, management, deposit, rent rises, location).
  If reviews are mostly old (5+ years), say so in basis.
- raw: list of {stars, age, text} for every written review you read (text shortened to ~300 chars), so the summary can be checked.
- shared_listing: if one listing clearly covers several of our residences (e.g. "Studentenhaus Danho" for several houses), say which ids.
- other_residences_seen: names of other student residences shown by Google ("People also search for") that are NOT in master.json.

Write the JSON array to the output file named in your task, saving after every 5 residences so nothing is lost.
Tiny WOKO/JUWO houses usually have no own listing; don't spend more than ~1 minute confirming that.
In the final reply: counts (with listing / without), and any listing you were unsure belonged to the residence.
