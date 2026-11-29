window.EMBEDDED_TRACES = {
  "presets": {
    "preset-clean": {
      "id": "preset-clean",
      "title": "Clean Narrowing (Fast Early Commit)",
      "text": "I want navy blue sneakers size 7 Loomsy under 4500 please",
      "tag": "clean",
      "description": "Progressively narrows until only 1 product remains, commits early at conversational closure.",
      "words": [
        "I",
        "want",
        "navy",
        "blue",
        "sneakers",
        "size",
        "7",
        "Loomsy",
        "under",
        "4500",
        "please"
      ],
      "total_words": 11,
      "steps": [
        {
          "t": 1,
          "word": "I",
          "text_so_far": "I",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "want",
          "text_so_far": "I want",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0091,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "navy",
          "text_so_far": "I want navy",
          "filters": {
            "colour": "navy"
          },
          "candidate_count": 100,
          "confidence": 0.003,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "blue",
          "text_so_far": "I want navy blue",
          "filters": {
            "colour": "navy"
          },
          "candidate_count": 100,
          "confidence": 0.003,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "sneakers",
          "text_so_far": "I want navy blue sneakers",
          "filters": {
            "category": "sneakers",
            "colour": "navy"
          },
          "candidate_count": 23,
          "confidence": 0.1061,
          "hazards": [
            "multiple_candidates: 23 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0135",
            "title": "Pacevo Canvas 5 Sneakers, Navy",
            "brand": "Pacevo",
            "category": "sneakers",
            "colour": "navy",
            "size": "6",
            "price": 2499,
            "description": "Canvas sneakers by Pacevo in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "size",
          "text_so_far": "I want navy blue sneakers size",
          "filters": {
            "category": "sneakers",
            "colour": "navy"
          },
          "candidate_count": 23,
          "confidence": 0.0931,
          "hazards": [
            "dangling_operator: 'size'",
            "multiple_candidates: 23 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0135",
            "title": "Pacevo Canvas 5 Sneakers, Navy",
            "brand": "Pacevo",
            "category": "sneakers",
            "colour": "navy",
            "size": "6",
            "price": 2499,
            "description": "Canvas sneakers by Pacevo in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "7",
          "text_so_far": "I want navy blue sneakers size 7",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "size": "7"
          },
          "candidate_count": 4,
          "confidence": 0.4175,
          "hazards": [
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0136",
            "title": "Pacevo Canvas 5 Sneakers, Navy",
            "brand": "Pacevo",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 2499,
            "description": "Canvas sneakers by Pacevo in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "Loomsy",
          "text_so_far": "I want navy blue sneakers size 7 Loomsy",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "brand": "Loomsy"
          },
          "candidate_count": 2,
          "confidence": 0.5999,
          "hazards": [
            "multiple_candidates: 2 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "under",
          "text_so_far": "I want navy blue sneakers size 7 Loomsy under",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "brand": "Loomsy"
          },
          "candidate_count": 2,
          "confidence": 0.5999,
          "hazards": [
            "dangling_operator: 'under'",
            "multiple_candidates: 2 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "4500",
          "text_so_far": "I want navy blue sneakers size 7 Loomsy under 4500",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "brand": "Loomsy",
            "budget_max": 4500
          },
          "candidate_count": 1,
          "confidence": 0.8917,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 11,
          "word": "please",
          "text_so_far": "I want navy blue sneakers size 7 Loomsy under 4500 please",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "brand": "Loomsy",
            "budget_max": 4500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": true,
          "committed_product": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": 11
        }
      ]
    },
    "preset-correction": {
      "id": "preset-correction",
      "title": "Mid-Stream Correction (Safety Recovery)",
      "text": "Looking for black kurtas XS wait actually maroon Tanaro under 1500",
      "tag": "correction",
      "description": "Refuses premature commitment when 'wait actually' arrives, rewrites colour to maroon, and safely commits to Tanaro XS.",
      "words": [
        "Looking",
        "for",
        "black",
        "kurtas",
        "XS",
        "wait",
        "actually",
        "maroon",
        "Tanaro",
        "under",
        "1500"
      ],
      "total_words": 11,
      "steps": [
        {
          "t": 1,
          "word": "Looking",
          "text_so_far": "Looking",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0091,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "for",
          "text_so_far": "Looking for",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0061,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0303",
            "title": "Loomsy V-Neck T-Shirt, Red",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "red",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in red. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "black",
          "text_so_far": "Looking for black",
          "filters": {
            "colour": "black"
          },
          "candidate_count": 100,
          "confidence": 0.0262,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0944",
            "title": "Loomsy Trucker Cap, Black",
            "brand": "Loomsy",
            "category": "caps",
            "colour": "black",
            "size": NaN,
            "price": 499,
            "description": "Trucker cap by Loomsy in black. Curved peak for sun."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "kurtas",
          "text_so_far": "Looking for black kurtas",
          "filters": {
            "category": "kurtas",
            "colour": "black"
          },
          "candidate_count": 0,
          "confidence": 0.2246,
          "hazards": [
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "XS",
          "text_so_far": "Looking for black kurtas XS",
          "filters": {
            "category": "kurtas",
            "colour": "black",
            "size": "XS"
          },
          "candidate_count": 0,
          "confidence": 0.3436,
          "hazards": [
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "wait",
          "text_so_far": "Looking for black kurtas XS wait",
          "filters": {
            "category": "kurtas",
            "colour": "black",
            "size": "XS"
          },
          "candidate_count": 0,
          "confidence": 0.0948,
          "hazards": [
            "correction_in_progress: awaiting replacement after 'None'",
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "actually",
          "text_so_far": "Looking for black kurtas XS wait actually",
          "filters": {
            "category": "kurtas",
            "colour": "black",
            "size": "XS"
          },
          "candidate_count": 0,
          "confidence": 0.1223,
          "hazards": [
            "correction_in_progress: awaiting replacement after 'None'",
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "maroon",
          "text_so_far": "Looking for black kurtas XS wait actually maroon",
          "filters": {
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS"
          },
          "candidate_count": 2,
          "confidence": 0.3326,
          "hazards": [
            "marker_in_flight: 'wait' in recent context",
            "multiple_candidates: 2 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0595",
            "title": "Kesar Loom Cotton Straight Kurta, Maroon",
            "brand": "Kesar Loom",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 2599,
            "description": "Cotton Straight kurta by Kesar Loom in maroon. Breathable cotton for everyday wear."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "Tanaro",
          "text_so_far": "Looking for black kurtas XS wait actually maroon Tanaro",
          "filters": {
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "brand": "Tanaro"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "marker_in_flight: 'actually' in recent context",
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "under",
          "text_so_far": "Looking for black kurtas XS wait actually maroon Tanaro under",
          "filters": {
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "brand": "Tanaro"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "dangling_operator: 'under'",
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "committed_at_word": null
        },
        {
          "t": 11,
          "word": "1500",
          "text_so_far": "Looking for black kurtas XS wait actually maroon Tanaro under 1500",
          "filters": {
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "brand": "Tanaro",
            "budget_max": 1500
          },
          "candidate_count": 1,
          "confidence": 0.9272,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "committed_at_word": null
        }
      ]
    },
    "preset-late-constraint": {
      "id": "preset-late-constraint",
      "title": "Late Constraint (Addition Trigger)",
      "text": "show me Sonquil headphones under 7,500, also, in blue for my brother",
      "tag": "late_constraint",
      "description": "Handles mid-utterance 'also, in blue' adding a deciding constraint before committing.",
      "words": [
        "show",
        "me",
        "Sonquil",
        "headphones",
        "under",
        "7,500,",
        "also,",
        "in",
        "blue",
        "for",
        "my",
        "brother"
      ],
      "total_words": 12,
      "steps": [
        {
          "t": 1,
          "word": "show",
          "text_so_far": "show",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "me",
          "text_so_far": "show me",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0091,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "Sonquil",
          "text_so_far": "show me Sonquil",
          "filters": {
            "brand": "Sonquil"
          },
          "candidate_count": 12,
          "confidence": 0.1038,
          "hazards": [
            "multiple_candidates: 12 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "headphones",
          "text_so_far": "show me Sonquil headphones",
          "filters": {
            "category": "headphones",
            "brand": "Sonquil"
          },
          "candidate_count": 12,
          "confidence": 0.1633,
          "hazards": [
            "multiple_candidates: 12 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "under",
          "text_so_far": "show me Sonquil headphones under",
          "filters": {
            "category": "headphones",
            "brand": "Sonquil"
          },
          "candidate_count": 12,
          "confidence": 0.1497,
          "hazards": [
            "dangling_operator: 'under'",
            "multiple_candidates: 12 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "7,500,",
          "text_so_far": "show me Sonquil headphones under 7,500,",
          "filters": {
            "category": "headphones",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 9,
          "confidence": 0.0936,
          "hazards": [
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "also,",
          "text_so_far": "show me Sonquil headphones under 7,500, also,",
          "filters": {
            "category": "headphones",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 9,
          "confidence": 0.0279,
          "hazards": [
            "marker_in_flight: 'also'",
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "in",
          "text_so_far": "show me Sonquil headphones under 7,500, also, in",
          "filters": {
            "category": "headphones",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 9,
          "confidence": 0.1038,
          "hazards": [
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "blue",
          "text_so_far": "show me Sonquil headphones under 7,500, also, in blue",
          "filters": {
            "category": "headphones",
            "colour": "blue",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 1,
          "confidence": 0.6792,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "for",
          "text_so_far": "show me Sonquil headphones under 7,500, also, in blue for",
          "filters": {
            "category": "headphones",
            "colour": "blue",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": true,
          "committed_product": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "top_candidate": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "committed_at_word": 10
        },
        {
          "t": 11,
          "word": "my",
          "text_so_far": "show me Sonquil headphones under 7,500, also, in blue for my",
          "filters": {
            "category": "headphones",
            "colour": "blue",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "top_candidate": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "committed_at_word": 10
        },
        {
          "t": 12,
          "word": "brother",
          "text_so_far": "show me Sonquil headphones under 7,500, also, in blue for my brother",
          "filters": {
            "category": "headphones",
            "colour": "blue",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "top_candidate": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "committed_at_word": 10
        }
      ]
    },
    "preset-hinglish": {
      "id": "preset-hinglish",
      "title": "Hinglish Code-Mixed Shopping",
      "text": "mujhe Pacevo runners chahiye 3000 se kam me neela colour size 9 please",
      "tag": "code_mixed",
      "description": "Natively extracts Hindi tokens ('mujhe', 'chahiye', 'se kam', 'neela') with zero errors.",
      "words": [
        "mujhe",
        "Pacevo",
        "runners",
        "chahiye",
        "3000",
        "se",
        "kam",
        "me",
        "neela",
        "colour",
        "size",
        "9",
        "please"
      ],
      "total_words": 13,
      "steps": [
        {
          "t": 1,
          "word": "mujhe",
          "text_so_far": "mujhe",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "Pacevo",
          "text_so_far": "mujhe Pacevo",
          "filters": {
            "brand": "Pacevo"
          },
          "candidate_count": 100,
          "confidence": 0.0236,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "runners",
          "text_so_far": "mujhe Pacevo runners",
          "filters": {
            "category": "running shoes",
            "brand": "Pacevo"
          },
          "candidate_count": 12,
          "confidence": 0.0936,
          "hazards": [
            "multiple_candidates: 12 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0053",
            "title": "Pacevo Drift Running Shoes, Blue",
            "brand": "Pacevo",
            "category": "running shoes",
            "colour": "blue",
            "size": "7",
            "price": 3899,
            "description": "Drift running shoes by Pacevo in blue. Light, breathable upper for tempo days."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "chahiye",
          "text_so_far": "mujhe Pacevo runners chahiye",
          "filters": {
            "category": "running shoes",
            "brand": "Pacevo"
          },
          "candidate_count": 12,
          "confidence": 0.1038,
          "hazards": [
            "multiple_candidates: 12 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0053",
            "title": "Pacevo Drift Running Shoes, Blue",
            "brand": "Pacevo",
            "category": "running shoes",
            "colour": "blue",
            "size": "7",
            "price": 3899,
            "description": "Drift running shoes by Pacevo in blue. Light, breathable upper for tempo days."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "3000",
          "text_so_far": "mujhe Pacevo runners chahiye 3000",
          "filters": {
            "category": "running shoes",
            "brand": "Pacevo"
          },
          "candidate_count": 12,
          "confidence": 0.1311,
          "hazards": [
            "multiple_candidates: 12 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0053",
            "title": "Pacevo Drift Running Shoes, Blue",
            "brand": "Pacevo",
            "category": "running shoes",
            "colour": "blue",
            "size": "7",
            "price": 3899,
            "description": "Drift running shoes by Pacevo in blue. Light, breathable upper for tempo days."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "se",
          "text_so_far": "mujhe Pacevo runners chahiye 3000 se",
          "filters": {
            "category": "running shoes",
            "brand": "Pacevo"
          },
          "candidate_count": 12,
          "confidence": 0.129,
          "hazards": [
            "multiple_candidates: 12 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0053",
            "title": "Pacevo Drift Running Shoes, Blue",
            "brand": "Pacevo",
            "category": "running shoes",
            "colour": "blue",
            "size": "7",
            "price": 3899,
            "description": "Drift running shoes by Pacevo in blue. Light, breathable upper for tempo days."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "kam",
          "text_so_far": "mujhe Pacevo runners chahiye 3000 se kam",
          "filters": {
            "category": "running shoes",
            "brand": "Pacevo",
            "budget_max": 3000
          },
          "candidate_count": 0,
          "confidence": 0.1089,
          "hazards": [
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "me",
          "text_so_far": "mujhe Pacevo runners chahiye 3000 se kam me",
          "filters": {
            "category": "running shoes",
            "brand": "Pacevo",
            "budget_max": 3000
          },
          "candidate_count": 0,
          "confidence": 0.1184,
          "hazards": [
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "neela",
          "text_so_far": "mujhe Pacevo runners chahiye 3000 se kam me neela",
          "filters": {
            "category": "running shoes",
            "colour": "blue",
            "brand": "Pacevo",
            "budget_max": 3000
          },
          "candidate_count": 0,
          "confidence": 0.2508,
          "hazards": [
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "colour",
          "text_so_far": "mujhe Pacevo runners chahiye 3000 se kam me neela colour",
          "filters": {
            "category": "running shoes",
            "colour": "blue",
            "brand": "Pacevo",
            "budget_max": 3000
          },
          "candidate_count": 0,
          "confidence": 0.3152,
          "hazards": [
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 11,
          "word": "size",
          "text_so_far": "mujhe Pacevo runners chahiye 3000 se kam me neela colour size",
          "filters": {
            "category": "running shoes",
            "colour": "blue",
            "brand": "Pacevo",
            "budget_max": 3000
          },
          "candidate_count": 0,
          "confidence": 0.2269,
          "hazards": [
            "dangling_operator: 'size'",
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 12,
          "word": "9",
          "text_so_far": "mujhe Pacevo runners chahiye 3000 se kam me neela colour size 9",
          "filters": {
            "category": "running shoes",
            "colour": "blue",
            "size": "9",
            "brand": "Pacevo",
            "budget_max": 3000
          },
          "candidate_count": 0,
          "confidence": 0.5324,
          "hazards": [
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 13,
          "word": "please",
          "text_so_far": "mujhe Pacevo runners chahiye 3000 se kam me neela colour size 9 please",
          "filters": {
            "category": "running shoes",
            "colour": "blue",
            "size": "9",
            "brand": "Pacevo",
            "budget_max": 3000
          },
          "candidate_count": 0,
          "confidence": 0.4802,
          "hazards": [
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        }
      ]
    }
  },
  "dev_examples": {
    "dev-0001": {
      "id": "dev-0001",
      "title": "Dev Request dev-0001 (plain)",
      "text": "hi, I want Loomsy navy blue casual sneakers within forty five hundred, size 7 if you have it",
      "tag": "plain",
      "words": [
        "hi,",
        "I",
        "want",
        "Loomsy",
        "navy",
        "blue",
        "casual",
        "sneakers",
        "within",
        "forty",
        "five",
        "hundred,",
        "size",
        "7",
        "if",
        "you",
        "have",
        "it"
      ],
      "total_words": 18,
      "steps": [
        {
          "t": 1,
          "word": "hi,",
          "text_so_far": "hi,",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "I",
          "text_so_far": "hi, I",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0091,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "want",
          "text_so_far": "hi, I want",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0156,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "Loomsy",
          "text_so_far": "hi, I want Loomsy",
          "filters": {
            "brand": "Loomsy"
          },
          "candidate_count": 100,
          "confidence": 0.0282,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0303",
            "title": "Loomsy V-Neck T-Shirt, Red",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "red",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in red. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "navy",
          "text_so_far": "hi, I want Loomsy navy",
          "filters": {
            "colour": "navy",
            "brand": "Loomsy"
          },
          "candidate_count": 29,
          "confidence": 0.0684,
          "hazards": [
            "multiple_candidates: 29 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0954",
            "title": "Loomsy Corduroy Cap, Navy",
            "brand": "Loomsy",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 599,
            "description": "Corduroy cap by Loomsy in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "blue",
          "text_so_far": "hi, I want Loomsy navy blue",
          "filters": {
            "colour": "navy",
            "brand": "Loomsy"
          },
          "candidate_count": 29,
          "confidence": 0.0684,
          "hazards": [
            "multiple_candidates: 29 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0954",
            "title": "Loomsy Corduroy Cap, Navy",
            "brand": "Loomsy",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 599,
            "description": "Corduroy cap by Loomsy in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "casual",
          "text_so_far": "hi, I want Loomsy navy blue casual",
          "filters": {
            "colour": "navy",
            "brand": "Loomsy"
          },
          "candidate_count": 29,
          "confidence": 0.0684,
          "hazards": [
            "multiple_candidates: 29 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0954",
            "title": "Loomsy Corduroy Cap, Navy",
            "brand": "Loomsy",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 599,
            "description": "Corduroy cap by Loomsy in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "sneakers",
          "text_so_far": "hi, I want Loomsy navy blue casual sneakers",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "brand": "Loomsy"
          },
          "candidate_count": 9,
          "confidence": 0.2037,
          "hazards": [
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "within",
          "text_so_far": "hi, I want Loomsy navy blue casual sneakers within",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "brand": "Loomsy"
          },
          "candidate_count": 9,
          "confidence": 0.1775,
          "hazards": [
            "dangling_operator: 'within'",
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "forty",
          "text_so_far": "hi, I want Loomsy navy blue casual sneakers within forty",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "brand": "Loomsy"
          },
          "candidate_count": 9,
          "confidence": 0.2547,
          "hazards": [
            "partial_number: 'forty'",
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 11,
          "word": "five",
          "text_so_far": "hi, I want Loomsy navy blue casual sneakers within forty five",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "brand": "Loomsy"
          },
          "candidate_count": 9,
          "confidence": 0.2269,
          "hazards": [
            "partial_number: 'five'",
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 12,
          "word": "hundred,",
          "text_so_far": "hi, I want Loomsy navy blue casual sneakers within forty five hundred,",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "brand": "Loomsy",
            "budget_max": 4500
          },
          "candidate_count": 5,
          "confidence": 0.1775,
          "hazards": [
            "multiple_candidates: 5 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 13,
          "word": "size",
          "text_so_far": "hi, I want Loomsy navy blue casual sneakers within forty five hundred, size",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "brand": "Loomsy",
            "budget_max": 4500
          },
          "candidate_count": 5,
          "confidence": 0.1612,
          "hazards": [
            "dangling_operator: 'size'",
            "multiple_candidates: 5 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 14,
          "word": "7",
          "text_so_far": "hi, I want Loomsy navy blue casual sneakers within forty five hundred, size 7",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "brand": "Loomsy",
            "budget_max": 4500
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": null
        },
        {
          "t": 15,
          "word": "if",
          "text_so_far": "hi, I want Loomsy navy blue casual sneakers within forty five hundred, size 7 if",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "brand": "Loomsy",
            "budget_max": 4500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": true,
          "committed_product": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": 15
        },
        {
          "t": 16,
          "word": "you",
          "text_so_far": "hi, I want Loomsy navy blue casual sneakers within forty five hundred, size 7 if you",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "brand": "Loomsy",
            "budget_max": 4500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": 15
        },
        {
          "t": 17,
          "word": "have",
          "text_so_far": "hi, I want Loomsy navy blue casual sneakers within forty five hundred, size 7 if you have",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "brand": "Loomsy",
            "budget_max": 4500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": 15
        },
        {
          "t": 18,
          "word": "it",
          "text_so_far": "hi, I want Loomsy navy blue casual sneakers within forty five hundred, size 7 if you have it",
          "filters": {
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "brand": "Loomsy",
            "budget_max": 4500
          },
          "candidate_count": 1,
          "confidence": 0.8917,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "top_candidate": {
            "product_id": "P0086",
            "title": "Loomsy Suede 4 Sneakers, Navy",
            "brand": "Loomsy",
            "category": "sneakers",
            "colour": "navy",
            "size": "7",
            "price": 4449,
            "description": "Suede sneakers by Loomsy in navy. Clean lines that go with jeans or chinos."
          },
          "committed_at_word": 15
        }
      ]
    },
    "dev-0002": {
      "id": "dev-0002",
      "title": "Dev Request dev-0002 (plain)",
      "text": "show me olive Urbanyx size 6 UK slides not more than seven hundred nothing too flashy",
      "tag": "plain",
      "words": [
        "show",
        "me",
        "olive",
        "Urbanyx",
        "size",
        "6",
        "UK",
        "slides",
        "not",
        "more",
        "than",
        "seven",
        "hundred",
        "nothing",
        "too",
        "flashy"
      ],
      "total_words": 16,
      "steps": [
        {
          "t": 1,
          "word": "show",
          "text_so_far": "show",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "me",
          "text_so_far": "show me",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0091,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "olive",
          "text_so_far": "show me olive",
          "filters": {
            "colour": "olive"
          },
          "candidate_count": 59,
          "confidence": 0.0282,
          "hazards": [
            "multiple_candidates: 59 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "Urbanyx",
          "text_so_far": "show me olive Urbanyx",
          "filters": {
            "colour": "olive",
            "brand": "Urbanyx"
          },
          "candidate_count": 24,
          "confidence": 0.0684,
          "hazards": [
            "multiple_candidates: 24 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "size",
          "text_so_far": "show me olive Urbanyx size",
          "filters": {
            "colour": "olive",
            "brand": "Urbanyx"
          },
          "candidate_count": 24,
          "confidence": 0.0407,
          "hazards": [
            "dangling_operator: 'size'",
            "multiple_candidates: 24 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "6",
          "text_so_far": "show me olive Urbanyx size 6",
          "filters": {
            "colour": "olive",
            "size": "6",
            "brand": "Urbanyx"
          },
          "candidate_count": 1,
          "confidence": 0.9058,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "UK",
          "text_so_far": "show me olive Urbanyx size 6 UK",
          "filters": {
            "colour": "olive",
            "size": "6",
            "brand": "Urbanyx"
          },
          "candidate_count": 1,
          "confidence": 0.9223,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "slides",
          "text_so_far": "show me olive Urbanyx size 6 UK slides",
          "filters": {
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "brand": "Urbanyx"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "not",
          "text_so_far": "show me olive Urbanyx size 6 UK slides not",
          "filters": {
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "brand": "Urbanyx"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "more",
          "text_so_far": "show me olive Urbanyx size 6 UK slides not more",
          "filters": {
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "brand": "Urbanyx"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 11,
          "word": "than",
          "text_so_far": "show me olive Urbanyx size 6 UK slides not more than",
          "filters": {
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "brand": "Urbanyx"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "dangling_operator: 'more than'",
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 12,
          "word": "seven",
          "text_so_far": "show me olive Urbanyx size 6 UK slides not more than seven",
          "filters": {
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "brand": "Urbanyx"
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [
            "partial_number: 'seven'",
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 13,
          "word": "hundred",
          "text_so_far": "show me olive Urbanyx size 6 UK slides not more than seven hundred",
          "filters": {
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "brand": "Urbanyx",
            "budget_max": 700
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 14,
          "word": "nothing",
          "text_so_far": "show me olive Urbanyx size 6 UK slides not more than seven hundred nothing",
          "filters": {
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "brand": "Urbanyx",
            "budget_max": 700
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": true,
          "committed_product": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": 14
        },
        {
          "t": 15,
          "word": "too",
          "text_so_far": "show me olive Urbanyx size 6 UK slides not more than seven hundred nothing too",
          "filters": {
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "brand": "Urbanyx",
            "budget_max": 700
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": 14
        },
        {
          "t": 16,
          "word": "flashy",
          "text_so_far": "show me olive Urbanyx size 6 UK slides not more than seven hundred nothing too flashy",
          "filters": {
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "brand": "Urbanyx",
            "budget_max": 700
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": 14
        }
      ]
    },
    "dev-0003": {
      "id": "dev-0003",
      "title": "Dev Request dev-0003 (correction)",
      "text": "show me maroon size M, oops, XS Tanaro kurta max 1500 for a wedding",
      "tag": "correction",
      "words": [
        "show",
        "me",
        "maroon",
        "size",
        "M,",
        "oops,",
        "XS",
        "Tanaro",
        "kurta",
        "max",
        "1500",
        "for",
        "a",
        "wedding"
      ],
      "total_words": 14,
      "steps": [
        {
          "t": 1,
          "word": "show",
          "text_so_far": "show",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "me",
          "text_so_far": "show me",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0091,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "maroon",
          "text_so_far": "show me maroon",
          "filters": {
            "colour": "maroon"
          },
          "candidate_count": 57,
          "confidence": 0.0435,
          "hazards": [
            "multiple_candidates: 57 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0306",
            "title": "Loomsy V-Neck T-Shirt, Maroon",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "maroon",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in maroon. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "size",
          "text_so_far": "show me maroon size",
          "filters": {
            "colour": "maroon"
          },
          "candidate_count": 57,
          "confidence": 0.0407,
          "hazards": [
            "dangling_operator: 'size'",
            "multiple_candidates: 57 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0306",
            "title": "Loomsy V-Neck T-Shirt, Maroon",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "maroon",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in maroon. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "M,",
          "text_so_far": "show me maroon size M,",
          "filters": {
            "colour": "maroon",
            "size": "M"
          },
          "candidate_count": 13,
          "confidence": 0.1775,
          "hazards": [
            "multiple_candidates: 13 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0306",
            "title": "Loomsy V-Neck T-Shirt, Maroon",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "maroon",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in maroon. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "oops,",
          "text_so_far": "show me maroon size M, oops,",
          "filters": {
            "colour": "maroon",
            "size": "M"
          },
          "candidate_count": 13,
          "confidence": 0.0445,
          "hazards": [
            "correction_in_progress: awaiting replacement after 'None'",
            "multiple_candidates: 13 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0306",
            "title": "Loomsy V-Neck T-Shirt, Maroon",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "maroon",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in maroon. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "XS",
          "text_so_far": "show me maroon size M, oops, XS",
          "filters": {
            "colour": "maroon",
            "size": "XS"
          },
          "candidate_count": 7,
          "confidence": 0.1633,
          "hazards": [
            "marker_in_flight: 'oops' in recent context",
            "multiple_candidates: 7 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0697",
            "title": "Strydo Pullover Hoodie, Maroon",
            "brand": "Strydo",
            "category": "hoodies",
            "colour": "maroon",
            "size": "XS",
            "price": 949,
            "description": "Pullover hoodie by Strydo in maroon. Heavyweight cotton blend."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "Tanaro",
          "text_so_far": "show me maroon size M, oops, XS Tanaro",
          "filters": {
            "colour": "maroon",
            "size": "XS",
            "brand": "Tanaro"
          },
          "candidate_count": 3,
          "confidence": 0.4184,
          "hazards": [
            "marker_in_flight: 'oops' in recent context",
            "multiple_candidates: 3 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "kurta",
          "text_so_far": "show me maroon size M, oops, XS Tanaro kurta",
          "filters": {
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "brand": "Tanaro"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "max",
          "text_so_far": "show me maroon size M, oops, XS Tanaro kurta max",
          "filters": {
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "brand": "Tanaro"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "dangling_operator: 'max'",
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "committed_at_word": null
        },
        {
          "t": 11,
          "word": "1500",
          "text_so_far": "show me maroon size M, oops, XS Tanaro kurta max 1500",
          "filters": {
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "brand": "Tanaro",
            "budget_max": 1500
          },
          "candidate_count": 1,
          "confidence": 0.9272,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "committed_at_word": null
        },
        {
          "t": 12,
          "word": "for",
          "text_so_far": "show me maroon size M, oops, XS Tanaro kurta max 1500 for",
          "filters": {
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "brand": "Tanaro",
            "budget_max": 1500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": true,
          "committed_product": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "top_candidate": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "committed_at_word": 12
        },
        {
          "t": 13,
          "word": "a",
          "text_so_far": "show me maroon size M, oops, XS Tanaro kurta max 1500 for a",
          "filters": {
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "brand": "Tanaro",
            "budget_max": 1500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "top_candidate": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "committed_at_word": 12
        },
        {
          "t": 14,
          "word": "wedding",
          "text_so_far": "show me maroon size M, oops, XS Tanaro kurta max 1500 for a wedding",
          "filters": {
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "brand": "Tanaro",
            "budget_max": 1500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "top_candidate": {
            "product_id": "P0553",
            "title": "Tanaro A-Line Kurta, Maroon",
            "brand": "Tanaro",
            "category": "kurtas",
            "colour": "maroon",
            "size": "XS",
            "price": 1049,
            "description": "A-Line kurta by Tanaro in maroon. Festive wear with fine embroidery."
          },
          "committed_at_word": 12
        }
      ]
    },
    "dev-0004": {
      "id": "dev-0004",
      "title": "Dev Request dev-0004 (plain)",
      "text": "I need black size 9 UK floaters by Strydo less than 0.8k for the gym",
      "tag": "plain",
      "words": [
        "I",
        "need",
        "black",
        "size",
        "9",
        "UK",
        "floaters",
        "by",
        "Strydo",
        "less",
        "than",
        "0.8k",
        "for",
        "the",
        "gym"
      ],
      "total_words": 15,
      "steps": [
        {
          "t": 1,
          "word": "I",
          "text_so_far": "I",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "need",
          "text_so_far": "I need",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0156,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "black",
          "text_so_far": "I need black",
          "filters": {
            "colour": "black"
          },
          "candidate_count": 100,
          "confidence": 0.003,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0962",
            "title": "Urbanyx Running Cap, Black",
            "brand": "Urbanyx",
            "category": "caps",
            "colour": "black",
            "size": NaN,
            "price": 399,
            "description": "Running cap by Urbanyx in black. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "size",
          "text_so_far": "I need black size",
          "filters": {
            "colour": "black"
          },
          "candidate_count": 100,
          "confidence": 0.0,
          "hazards": [
            "dangling_operator: 'size'",
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0940",
            "title": "Strydo Running Cap, Black",
            "brand": "Strydo",
            "category": "caps",
            "colour": "black",
            "size": NaN,
            "price": 499,
            "description": "Running cap by Strydo in black. Adjustable strap, one size fits most."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "9",
          "text_so_far": "I need black size 9",
          "filters": {
            "colour": "black",
            "size": "9"
          },
          "candidate_count": 13,
          "confidence": 0.1775,
          "hazards": [
            "multiple_candidates: 13 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0170",
            "title": "Urbanyx Trek 2 Sandals, Black",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Trek sandals by Urbanyx in black. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "UK",
          "text_so_far": "I need black size 9 UK",
          "filters": {
            "colour": "black",
            "size": "9"
          },
          "candidate_count": 13,
          "confidence": 0.2269,
          "hazards": [
            "multiple_candidates: 13 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0170",
            "title": "Urbanyx Trek 2 Sandals, Black",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Trek sandals by Urbanyx in black. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "floaters",
          "text_so_far": "I need black size 9 UK floaters",
          "filters": {
            "category": "sandals",
            "colour": "black",
            "size": "9"
          },
          "candidate_count": 7,
          "confidence": 0.3714,
          "hazards": [
            "multiple_candidates: 7 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0170",
            "title": "Urbanyx Trek 2 Sandals, Black",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Trek sandals by Urbanyx in black. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "by",
          "text_so_far": "I need black size 9 UK floaters by",
          "filters": {
            "category": "sandals",
            "colour": "black",
            "size": "9"
          },
          "candidate_count": 7,
          "confidence": 0.4184,
          "hazards": [
            "multiple_candidates: 7 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0170",
            "title": "Urbanyx Trek 2 Sandals, Black",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Trek sandals by Urbanyx in black. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "Strydo",
          "text_so_far": "I need black size 9 UK floaters by Strydo",
          "filters": {
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "brand": "Strydo"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0206",
            "title": "Strydo Strap Sandals, Black",
            "brand": "Strydo",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Strap sandals by Strydo in black. Easy on, easy off."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "less",
          "text_so_far": "I need black size 9 UK floaters by Strydo less",
          "filters": {
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "brand": "Strydo"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "dangling_operator: 'less'",
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0206",
            "title": "Strydo Strap Sandals, Black",
            "brand": "Strydo",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Strap sandals by Strydo in black. Easy on, easy off."
          },
          "committed_at_word": null
        },
        {
          "t": 11,
          "word": "than",
          "text_so_far": "I need black size 9 UK floaters by Strydo less than",
          "filters": {
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "brand": "Strydo"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "dangling_operator: 'less than'",
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0206",
            "title": "Strydo Strap Sandals, Black",
            "brand": "Strydo",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Strap sandals by Strydo in black. Easy on, easy off."
          },
          "committed_at_word": null
        },
        {
          "t": 12,
          "word": "0.8k",
          "text_so_far": "I need black size 9 UK floaters by Strydo less than 0.8k",
          "filters": {
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "brand": "Strydo",
            "budget_max": 800
          },
          "candidate_count": 1,
          "confidence": 0.9272,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0206",
            "title": "Strydo Strap Sandals, Black",
            "brand": "Strydo",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Strap sandals by Strydo in black. Easy on, easy off."
          },
          "committed_at_word": null
        },
        {
          "t": 13,
          "word": "for",
          "text_so_far": "I need black size 9 UK floaters by Strydo less than 0.8k for",
          "filters": {
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "brand": "Strydo",
            "budget_max": 800
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": true,
          "committed_product": {
            "product_id": "P0206",
            "title": "Strydo Strap Sandals, Black",
            "brand": "Strydo",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Strap sandals by Strydo in black. Easy on, easy off."
          },
          "top_candidate": {
            "product_id": "P0206",
            "title": "Strydo Strap Sandals, Black",
            "brand": "Strydo",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Strap sandals by Strydo in black. Easy on, easy off."
          },
          "committed_at_word": 13
        },
        {
          "t": 14,
          "word": "the",
          "text_so_far": "I need black size 9 UK floaters by Strydo less than 0.8k for the",
          "filters": {
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "brand": "Strydo",
            "budget_max": 800
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0206",
            "title": "Strydo Strap Sandals, Black",
            "brand": "Strydo",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Strap sandals by Strydo in black. Easy on, easy off."
          },
          "top_candidate": {
            "product_id": "P0206",
            "title": "Strydo Strap Sandals, Black",
            "brand": "Strydo",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Strap sandals by Strydo in black. Easy on, easy off."
          },
          "committed_at_word": 13
        },
        {
          "t": 15,
          "word": "gym",
          "text_so_far": "I need black size 9 UK floaters by Strydo less than 0.8k for the gym",
          "filters": {
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "brand": "Strydo",
            "budget_max": 800
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0206",
            "title": "Strydo Strap Sandals, Black",
            "brand": "Strydo",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Strap sandals by Strydo in black. Easy on, easy off."
          },
          "top_candidate": {
            "product_id": "P0206",
            "title": "Strydo Strap Sandals, Black",
            "brand": "Strydo",
            "category": "sandals",
            "colour": "black",
            "size": "9",
            "price": 699,
            "description": "Strap sandals by Strydo in black. Easy on, easy off."
          },
          "committed_at_word": 13
        }
      ]
    },
    "dev-0005": {
      "id": "dev-0005",
      "title": "Dev Request dev-0005 (plain)",
      "text": "hey, do you have any maroon Loomsy dress not more than twenty five hundred, size XS",
      "tag": "plain",
      "words": [
        "hey,",
        "do",
        "you",
        "have",
        "any",
        "maroon",
        "Loomsy",
        "dress",
        "not",
        "more",
        "than",
        "twenty",
        "five",
        "hundred,",
        "size",
        "XS"
      ],
      "total_words": 16,
      "steps": [
        {
          "t": 1,
          "word": "hey,",
          "text_so_far": "hey,",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "do",
          "text_so_far": "hey, do",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "partial_number: 'do'",
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "you",
          "text_so_far": "hey, do you",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0404",
            "title": "Northweft Relaxed Jeans, Blue",
            "brand": "Northweft",
            "category": "jeans",
            "colour": "blue",
            "size": "30",
            "price": 1699,
            "description": "Relaxed jeans by Northweft in blue. Stretch denim that moves with you."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "have",
          "text_so_far": "hey, do you have",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0404",
            "title": "Northweft Relaxed Jeans, Blue",
            "brand": "Northweft",
            "category": "jeans",
            "colour": "blue",
            "size": "30",
            "price": 1699,
            "description": "Relaxed jeans by Northweft in blue. Stretch denim that moves with you."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "any",
          "text_so_far": "hey, do you have any",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0404",
            "title": "Northweft Relaxed Jeans, Blue",
            "brand": "Northweft",
            "category": "jeans",
            "colour": "blue",
            "size": "30",
            "price": 1699,
            "description": "Relaxed jeans by Northweft in blue. Stretch denim that moves with you."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "maroon",
          "text_so_far": "hey, do you have any maroon",
          "filters": {
            "colour": "maroon"
          },
          "candidate_count": 57,
          "confidence": 0.077,
          "hazards": [
            "multiple_candidates: 57 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0306",
            "title": "Loomsy V-Neck T-Shirt, Maroon",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "maroon",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in maroon. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "Loomsy",
          "text_so_far": "hey, do you have any maroon Loomsy",
          "filters": {
            "colour": "maroon",
            "brand": "Loomsy"
          },
          "candidate_count": 11,
          "confidence": 0.16,
          "hazards": [
            "multiple_candidates: 11 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0306",
            "title": "Loomsy V-Neck T-Shirt, Maroon",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "maroon",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in maroon. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "dress",
          "text_so_far": "hey, do you have any maroon Loomsy dress",
          "filters": {
            "category": "dresses",
            "colour": "maroon",
            "brand": "Loomsy"
          },
          "candidate_count": 4,
          "confidence": 0.2786,
          "hazards": [
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0511",
            "title": "Loomsy Shirt Dress, Maroon",
            "brand": "Loomsy",
            "category": "dresses",
            "colour": "maroon",
            "size": "XS",
            "price": 1149,
            "description": "Shirt dress by Loomsy in maroon. Light fabric for summer evenings."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "not",
          "text_so_far": "hey, do you have any maroon Loomsy dress not",
          "filters": {
            "category": "dresses",
            "colour": "maroon",
            "brand": "Loomsy"
          },
          "candidate_count": 4,
          "confidence": 0.3622,
          "hazards": [
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0511",
            "title": "Loomsy Shirt Dress, Maroon",
            "brand": "Loomsy",
            "category": "dresses",
            "colour": "maroon",
            "size": "XS",
            "price": 1149,
            "description": "Shirt dress by Loomsy in maroon. Light fabric for summer evenings."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "more",
          "text_so_far": "hey, do you have any maroon Loomsy dress not more",
          "filters": {
            "category": "dresses",
            "colour": "maroon",
            "brand": "Loomsy"
          },
          "candidate_count": 4,
          "confidence": 0.4184,
          "hazards": [
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0511",
            "title": "Loomsy Shirt Dress, Maroon",
            "brand": "Loomsy",
            "category": "dresses",
            "colour": "maroon",
            "size": "XS",
            "price": 1149,
            "description": "Shirt dress by Loomsy in maroon. Light fabric for summer evenings."
          },
          "committed_at_word": null
        },
        {
          "t": 11,
          "word": "than",
          "text_so_far": "hey, do you have any maroon Loomsy dress not more than",
          "filters": {
            "category": "dresses",
            "colour": "maroon",
            "brand": "Loomsy"
          },
          "candidate_count": 4,
          "confidence": 0.308,
          "hazards": [
            "dangling_operator: 'more than'",
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0511",
            "title": "Loomsy Shirt Dress, Maroon",
            "brand": "Loomsy",
            "category": "dresses",
            "colour": "maroon",
            "size": "XS",
            "price": 1149,
            "description": "Shirt dress by Loomsy in maroon. Light fabric for summer evenings."
          },
          "committed_at_word": null
        },
        {
          "t": 12,
          "word": "twenty",
          "text_so_far": "hey, do you have any maroon Loomsy dress not more than twenty",
          "filters": {
            "category": "dresses",
            "colour": "maroon",
            "brand": "Loomsy"
          },
          "candidate_count": 4,
          "confidence": 0.4184,
          "hazards": [
            "partial_number: 'twenty'",
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0511",
            "title": "Loomsy Shirt Dress, Maroon",
            "brand": "Loomsy",
            "category": "dresses",
            "colour": "maroon",
            "size": "XS",
            "price": 1149,
            "description": "Shirt dress by Loomsy in maroon. Light fabric for summer evenings."
          },
          "committed_at_word": null
        },
        {
          "t": 13,
          "word": "five",
          "text_so_far": "hey, do you have any maroon Loomsy dress not more than twenty five",
          "filters": {
            "category": "dresses",
            "colour": "maroon",
            "brand": "Loomsy"
          },
          "candidate_count": 4,
          "confidence": 0.4645,
          "hazards": [
            "partial_number: 'five'",
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0511",
            "title": "Loomsy Shirt Dress, Maroon",
            "brand": "Loomsy",
            "category": "dresses",
            "colour": "maroon",
            "size": "XS",
            "price": 1149,
            "description": "Shirt dress by Loomsy in maroon. Light fabric for summer evenings."
          },
          "committed_at_word": null
        },
        {
          "t": 14,
          "word": "hundred,",
          "text_so_far": "hey, do you have any maroon Loomsy dress not more than twenty five hundred,",
          "filters": {
            "category": "dresses",
            "colour": "maroon",
            "brand": "Loomsy",
            "budget_max": 2500
          },
          "candidate_count": 4,
          "confidence": 0.2269,
          "hazards": [
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0511",
            "title": "Loomsy Shirt Dress, Maroon",
            "brand": "Loomsy",
            "category": "dresses",
            "colour": "maroon",
            "size": "XS",
            "price": 1149,
            "description": "Shirt dress by Loomsy in maroon. Light fabric for summer evenings."
          },
          "committed_at_word": null
        },
        {
          "t": 15,
          "word": "size",
          "text_so_far": "hey, do you have any maroon Loomsy dress not more than twenty five hundred, size",
          "filters": {
            "category": "dresses",
            "colour": "maroon",
            "brand": "Loomsy",
            "budget_max": 2500
          },
          "candidate_count": 4,
          "confidence": 0.1633,
          "hazards": [
            "dangling_operator: 'size'",
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0511",
            "title": "Loomsy Shirt Dress, Maroon",
            "brand": "Loomsy",
            "category": "dresses",
            "colour": "maroon",
            "size": "XS",
            "price": 1149,
            "description": "Shirt dress by Loomsy in maroon. Light fabric for summer evenings."
          },
          "committed_at_word": null
        },
        {
          "t": 16,
          "word": "XS",
          "text_so_far": "hey, do you have any maroon Loomsy dress not more than twenty five hundred, size XS",
          "filters": {
            "category": "dresses",
            "colour": "maroon",
            "size": "XS",
            "brand": "Loomsy",
            "budget_max": 2500
          },
          "candidate_count": 1,
          "confidence": 0.9223,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0511",
            "title": "Loomsy Shirt Dress, Maroon",
            "brand": "Loomsy",
            "category": "dresses",
            "colour": "maroon",
            "size": "XS",
            "price": 1149,
            "description": "Shirt dress by Loomsy in maroon. Light fabric for summer evenings."
          },
          "committed_at_word": null
        }
      ]
    },
    "dev-0006": {
      "id": "dev-0006",
      "title": "Dev Request dev-0006 (late_constraint)",
      "text": "show me Sonquil headphones under 7,500, also, in blue for my brother",
      "tag": "late_constraint",
      "words": [
        "show",
        "me",
        "Sonquil",
        "headphones",
        "under",
        "7,500,",
        "also,",
        "in",
        "blue",
        "for",
        "my",
        "brother"
      ],
      "total_words": 12,
      "steps": [
        {
          "t": 1,
          "word": "show",
          "text_so_far": "show",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "me",
          "text_so_far": "show me",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0091,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "Sonquil",
          "text_so_far": "show me Sonquil",
          "filters": {
            "brand": "Sonquil"
          },
          "candidate_count": 12,
          "confidence": 0.1038,
          "hazards": [
            "multiple_candidates: 12 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "headphones",
          "text_so_far": "show me Sonquil headphones",
          "filters": {
            "category": "headphones",
            "brand": "Sonquil"
          },
          "candidate_count": 12,
          "confidence": 0.1633,
          "hazards": [
            "multiple_candidates: 12 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "under",
          "text_so_far": "show me Sonquil headphones under",
          "filters": {
            "category": "headphones",
            "brand": "Sonquil"
          },
          "candidate_count": 12,
          "confidence": 0.1497,
          "hazards": [
            "dangling_operator: 'under'",
            "multiple_candidates: 12 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "7,500,",
          "text_so_far": "show me Sonquil headphones under 7,500,",
          "filters": {
            "category": "headphones",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 9,
          "confidence": 0.0936,
          "hazards": [
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "also,",
          "text_so_far": "show me Sonquil headphones under 7,500, also,",
          "filters": {
            "category": "headphones",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 9,
          "confidence": 0.0279,
          "hazards": [
            "marker_in_flight: 'also'",
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "in",
          "text_so_far": "show me Sonquil headphones under 7,500, also, in",
          "filters": {
            "category": "headphones",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 9,
          "confidence": 0.1038,
          "hazards": [
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0980",
            "title": "Sonquil Bass Wireless Headphones, Grey",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "grey",
            "size": NaN,
            "price": 749,
            "description": "Bass Wireless headphones by Sonquil in grey. Fast charging: 10 minutes for 5 hours."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "blue",
          "text_so_far": "show me Sonquil headphones under 7,500, also, in blue",
          "filters": {
            "category": "headphones",
            "colour": "blue",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 1,
          "confidence": 0.6792,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "for",
          "text_so_far": "show me Sonquil headphones under 7,500, also, in blue for",
          "filters": {
            "category": "headphones",
            "colour": "blue",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": true,
          "committed_product": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "top_candidate": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "committed_at_word": 10
        },
        {
          "t": 11,
          "word": "my",
          "text_so_far": "show me Sonquil headphones under 7,500, also, in blue for my",
          "filters": {
            "category": "headphones",
            "colour": "blue",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "top_candidate": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "committed_at_word": 10
        },
        {
          "t": 12,
          "word": "brother",
          "text_so_far": "show me Sonquil headphones under 7,500, also, in blue for my brother",
          "filters": {
            "category": "headphones",
            "colour": "blue",
            "brand": "Sonquil",
            "budget_max": 7500
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "top_candidate": {
            "product_id": "P0982",
            "title": "Sonquil Wireless On-Ear Headphones, Blue",
            "brand": "Sonquil",
            "category": "headphones",
            "colour": "blue",
            "size": NaN,
            "price": 6799,
            "description": "Wireless On-Ear headphones by Sonquil in blue. Up to 40 hours of playback."
          },
          "committed_at_word": 10
        }
      ]
    },
    "dev-0007": {
      "id": "dev-0007",
      "title": "Dev Request dev-0007 (plain)",
      "text": "Urbanyx olive green hooded sweatshirt small below one thousand five hundred",
      "tag": "plain",
      "words": [
        "Urbanyx",
        "olive",
        "green",
        "hooded",
        "sweatshirt",
        "small",
        "below",
        "one",
        "thousand",
        "five",
        "hundred"
      ],
      "total_words": 11,
      "steps": [
        {
          "t": 1,
          "word": "Urbanyx",
          "text_so_far": "Urbanyx",
          "filters": {
            "brand": "Urbanyx"
          },
          "candidate_count": 100,
          "confidence": 0.0,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0961",
            "title": "Urbanyx Running Cap, Red",
            "brand": "Urbanyx",
            "category": "caps",
            "colour": "red",
            "size": NaN,
            "price": 399,
            "description": "Running cap by Urbanyx in red. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "olive",
          "text_so_far": "Urbanyx olive",
          "filters": {
            "colour": "olive",
            "brand": "Urbanyx"
          },
          "candidate_count": 24,
          "confidence": 0.0407,
          "hazards": [
            "multiple_candidates: 24 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "green",
          "text_so_far": "Urbanyx olive green",
          "filters": {
            "colour": "olive",
            "brand": "Urbanyx"
          },
          "candidate_count": 24,
          "confidence": 0.0407,
          "hazards": [
            "multiple_candidates: 24 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "hooded",
          "text_so_far": "Urbanyx olive green hooded",
          "filters": {
            "colour": "olive",
            "brand": "Urbanyx"
          },
          "candidate_count": 24,
          "confidence": 0.0684,
          "hazards": [
            "multiple_candidates: 24 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "sweatshirt",
          "text_so_far": "Urbanyx olive green hooded sweatshirt",
          "filters": {
            "category": "hoodies",
            "colour": "olive",
            "brand": "Urbanyx"
          },
          "candidate_count": 4,
          "confidence": 0.2037,
          "hazards": [
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0677",
            "title": "Urbanyx Fleece Hoodie, Olive",
            "brand": "Urbanyx",
            "category": "hoodies",
            "colour": "olive",
            "size": "XS",
            "price": 1249,
            "description": "Fleece hoodie by Urbanyx in olive. Brushed fleece inside for winter mornings."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "small",
          "text_so_far": "Urbanyx olive green hooded sweatshirt small",
          "filters": {
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "brand": "Urbanyx"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0678",
            "title": "Urbanyx Fleece Hoodie, Olive",
            "brand": "Urbanyx",
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "price": 1249,
            "description": "Fleece hoodie by Urbanyx in olive. Brushed fleece inside for winter mornings."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "below",
          "text_so_far": "Urbanyx olive green hooded sweatshirt small below",
          "filters": {
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "brand": "Urbanyx"
          },
          "candidate_count": 1,
          "confidence": 0.9223,
          "hazards": [
            "dangling_operator: 'below'",
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0678",
            "title": "Urbanyx Fleece Hoodie, Olive",
            "brand": "Urbanyx",
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "price": 1249,
            "description": "Fleece hoodie by Urbanyx in olive. Brushed fleece inside for winter mornings."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "one",
          "text_so_far": "Urbanyx olive green hooded sweatshirt small below one",
          "filters": {
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "brand": "Urbanyx"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "partial_number: 'one'",
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0678",
            "title": "Urbanyx Fleece Hoodie, Olive",
            "brand": "Urbanyx",
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "price": 1249,
            "description": "Fleece hoodie by Urbanyx in olive. Brushed fleece inside for winter mornings."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "thousand",
          "text_so_far": "Urbanyx olive green hooded sweatshirt small below one thousand",
          "filters": {
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "brand": "Urbanyx",
            "budget_max": 1000
          },
          "candidate_count": 0,
          "confidence": 0.2269,
          "hazards": [
            "marker_in_flight: 'and'",
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "five",
          "text_so_far": "Urbanyx olive green hooded sweatshirt small below one thousand five",
          "filters": {
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "brand": "Urbanyx",
            "budget_max": 1005
          },
          "candidate_count": 0,
          "confidence": 0.3152,
          "hazards": [
            "partial_number: 'five'",
            "zero_candidates: no product matches active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": null,
          "committed_at_word": null
        },
        {
          "t": 11,
          "word": "hundred",
          "text_so_far": "Urbanyx olive green hooded sweatshirt small below one thousand five hundred",
          "filters": {
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "brand": "Urbanyx",
            "budget_max": 1500
          },
          "candidate_count": 1,
          "confidence": 0.8917,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0678",
            "title": "Urbanyx Fleece Hoodie, Olive",
            "brand": "Urbanyx",
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "price": 1249,
            "description": "Fleece hoodie by Urbanyx in olive. Brushed fleece inside for winter mornings."
          },
          "committed_at_word": null
        }
      ]
    },
    "dev-0008": {
      "id": "dev-0008",
      "title": "Dev Request dev-0008 (plain)",
      "text": "looking for t shirt only Pacevo, in red, size XS if you have it",
      "tag": "plain",
      "words": [
        "looking",
        "for",
        "t",
        "shirt",
        "only",
        "Pacevo,",
        "in",
        "red,",
        "size",
        "XS",
        "if",
        "you",
        "have",
        "it"
      ],
      "total_words": 14,
      "steps": [
        {
          "t": 1,
          "word": "looking",
          "text_so_far": "looking",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0091,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "for",
          "text_so_far": "looking for",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0061,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0303",
            "title": "Loomsy V-Neck T-Shirt, Red",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "red",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in red. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "t",
          "text_so_far": "looking for t",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0091,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0303",
            "title": "Loomsy V-Neck T-Shirt, Red",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "red",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in red. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "shirt",
          "text_so_far": "looking for t shirt",
          "filters": {
            "category": "t-shirts"
          },
          "candidate_count": 78,
          "confidence": 0.0359,
          "hazards": [
            "multiple_candidates: 78 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0303",
            "title": "Loomsy V-Neck T-Shirt, Red",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "red",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in red. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "only",
          "text_so_far": "looking for t shirt only",
          "filters": {
            "category": "t-shirts"
          },
          "candidate_count": 78,
          "confidence": 0.0407,
          "hazards": [
            "multiple_candidates: 78 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0303",
            "title": "Loomsy V-Neck T-Shirt, Red",
            "brand": "Loomsy",
            "category": "t-shirts",
            "colour": "red",
            "size": "M",
            "price": 449,
            "description": "V-Neck t-shirt by Loomsy in red. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "Pacevo,",
          "text_so_far": "looking for t shirt only Pacevo,",
          "filters": {
            "category": "t-shirts",
            "brand": "Pacevo"
          },
          "candidate_count": 27,
          "confidence": 0.0936,
          "hazards": [
            "multiple_candidates: 27 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0234",
            "title": "Pacevo Graphic Print T-Shirt, Grey",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "grey",
            "size": "XS",
            "price": 1099,
            "description": "Graphic Print t-shirt by Pacevo in grey. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "in",
          "text_so_far": "looking for t shirt only Pacevo, in",
          "filters": {
            "category": "t-shirts",
            "brand": "Pacevo"
          },
          "candidate_count": 27,
          "confidence": 0.0936,
          "hazards": [
            "multiple_candidates: 27 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0234",
            "title": "Pacevo Graphic Print T-Shirt, Grey",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "grey",
            "size": "XS",
            "price": 1099,
            "description": "Graphic Print t-shirt by Pacevo in grey. Breathable jersey for hot days."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "red,",
          "text_so_far": "looking for t shirt only Pacevo, in red,",
          "filters": {
            "category": "t-shirts",
            "colour": "red",
            "brand": "Pacevo"
          },
          "candidate_count": 3,
          "confidence": 0.4184,
          "hazards": [
            "multiple_candidates: 3 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0266",
            "title": "Pacevo Regular Fit T-Shirt, Red",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "price": 749,
            "description": "Regular Fit t-shirt by Pacevo in red. Soft combed cotton, holds its shape after washing."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "size",
          "text_so_far": "looking for t shirt only Pacevo, in red, size",
          "filters": {
            "category": "t-shirts",
            "colour": "red",
            "brand": "Pacevo"
          },
          "candidate_count": 3,
          "confidence": 0.2786,
          "hazards": [
            "dangling_operator: 'size'",
            "multiple_candidates: 3 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0266",
            "title": "Pacevo Regular Fit T-Shirt, Red",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "price": 749,
            "description": "Regular Fit t-shirt by Pacevo in red. Soft combed cotton, holds its shape after washing."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "XS",
          "text_so_far": "looking for t shirt only Pacevo, in red, size XS",
          "filters": {
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "brand": "Pacevo"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0266",
            "title": "Pacevo Regular Fit T-Shirt, Red",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "price": 749,
            "description": "Regular Fit t-shirt by Pacevo in red. Soft combed cotton, holds its shape after washing."
          },
          "committed_at_word": null
        },
        {
          "t": 11,
          "word": "if",
          "text_so_far": "looking for t shirt only Pacevo, in red, size XS if",
          "filters": {
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "brand": "Pacevo"
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": true,
          "committed_product": {
            "product_id": "P0266",
            "title": "Pacevo Regular Fit T-Shirt, Red",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "price": 749,
            "description": "Regular Fit t-shirt by Pacevo in red. Soft combed cotton, holds its shape after washing."
          },
          "top_candidate": {
            "product_id": "P0266",
            "title": "Pacevo Regular Fit T-Shirt, Red",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "price": 749,
            "description": "Regular Fit t-shirt by Pacevo in red. Soft combed cotton, holds its shape after washing."
          },
          "committed_at_word": 11
        },
        {
          "t": 12,
          "word": "you",
          "text_so_far": "looking for t shirt only Pacevo, in red, size XS if you",
          "filters": {
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "brand": "Pacevo"
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0266",
            "title": "Pacevo Regular Fit T-Shirt, Red",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "price": 749,
            "description": "Regular Fit t-shirt by Pacevo in red. Soft combed cotton, holds its shape after washing."
          },
          "top_candidate": {
            "product_id": "P0266",
            "title": "Pacevo Regular Fit T-Shirt, Red",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "price": 749,
            "description": "Regular Fit t-shirt by Pacevo in red. Soft combed cotton, holds its shape after washing."
          },
          "committed_at_word": 11
        },
        {
          "t": 13,
          "word": "have",
          "text_so_far": "looking for t shirt only Pacevo, in red, size XS if you have",
          "filters": {
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "brand": "Pacevo"
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0266",
            "title": "Pacevo Regular Fit T-Shirt, Red",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "price": 749,
            "description": "Regular Fit t-shirt by Pacevo in red. Soft combed cotton, holds its shape after washing."
          },
          "top_candidate": {
            "product_id": "P0266",
            "title": "Pacevo Regular Fit T-Shirt, Red",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "price": 749,
            "description": "Regular Fit t-shirt by Pacevo in red. Soft combed cotton, holds its shape after washing."
          },
          "committed_at_word": 11
        },
        {
          "t": 14,
          "word": "it",
          "text_so_far": "looking for t shirt only Pacevo, in red, size XS if you have it",
          "filters": {
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "brand": "Pacevo"
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0266",
            "title": "Pacevo Regular Fit T-Shirt, Red",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "price": 749,
            "description": "Regular Fit t-shirt by Pacevo in red. Soft combed cotton, holds its shape after washing."
          },
          "top_candidate": {
            "product_id": "P0266",
            "title": "Pacevo Regular Fit T-Shirt, Red",
            "brand": "Pacevo",
            "category": "t-shirts",
            "colour": "red",
            "size": "XS",
            "price": 749,
            "description": "Regular Fit t-shirt by Pacevo in red. Soft combed cotton, holds its shape after washing."
          },
          "committed_at_word": 11
        }
      ]
    },
    "dev-0009": {
      "id": "dev-0009",
      "title": "Dev Request dev-0009 (plain)",
      "text": "show me olive hooded sweatshirt up to \u20b91500, XS",
      "tag": "plain",
      "words": [
        "show",
        "me",
        "olive",
        "hooded",
        "sweatshirt",
        "up",
        "to",
        "\u20b91500,",
        "XS"
      ],
      "total_words": 9,
      "steps": [
        {
          "t": 1,
          "word": "show",
          "text_so_far": "show",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "me",
          "text_so_far": "show me",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0091,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "olive",
          "text_so_far": "show me olive",
          "filters": {
            "colour": "olive"
          },
          "candidate_count": 59,
          "confidence": 0.0282,
          "hazards": [
            "multiple_candidates: 59 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "hooded",
          "text_so_far": "show me olive hooded",
          "filters": {
            "colour": "olive"
          },
          "candidate_count": 59,
          "confidence": 0.0282,
          "hazards": [
            "multiple_candidates: 59 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0171",
            "title": "Urbanyx Trek 2 Sandals, Olive",
            "brand": "Urbanyx",
            "category": "sandals",
            "colour": "olive",
            "size": "6",
            "price": 699,
            "description": "Trek sandals by Urbanyx in olive. Water-friendly straps for the monsoon."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "sweatshirt",
          "text_so_far": "show me olive hooded sweatshirt",
          "filters": {
            "category": "hoodies",
            "colour": "olive"
          },
          "candidate_count": 8,
          "confidence": 0.1223,
          "hazards": [
            "multiple_candidates: 8 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0689",
            "title": "Strydo Zip-Through Hoodie, Olive",
            "brand": "Strydo",
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "price": 1199,
            "description": "Zip-Through hoodie by Strydo in olive. Brushed fleece inside for winter mornings."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "up",
          "text_so_far": "show me olive hooded sweatshirt up",
          "filters": {
            "category": "hoodies",
            "colour": "olive"
          },
          "candidate_count": 8,
          "confidence": 0.1061,
          "hazards": [
            "dangling_operator: 'up'",
            "multiple_candidates: 8 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0689",
            "title": "Strydo Zip-Through Hoodie, Olive",
            "brand": "Strydo",
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "price": 1199,
            "description": "Zip-Through hoodie by Strydo in olive. Brushed fleece inside for winter mornings."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "to",
          "text_so_far": "show me olive hooded sweatshirt up to",
          "filters": {
            "category": "hoodies",
            "colour": "olive"
          },
          "candidate_count": 8,
          "confidence": 0.1188,
          "hazards": [
            "dangling_operator: 'up to'",
            "multiple_candidates: 8 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0689",
            "title": "Strydo Zip-Through Hoodie, Olive",
            "brand": "Strydo",
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "price": 1199,
            "description": "Zip-Through hoodie by Strydo in olive. Brushed fleece inside for winter mornings."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "\u20b91500,",
          "text_so_far": "show me olive hooded sweatshirt up to \u20b91500,",
          "filters": {
            "category": "hoodies",
            "colour": "olive",
            "budget_max": 1500
          },
          "candidate_count": 8,
          "confidence": 0.077,
          "hazards": [
            "multiple_candidates: 8 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0689",
            "title": "Strydo Zip-Through Hoodie, Olive",
            "brand": "Strydo",
            "category": "hoodies",
            "colour": "olive",
            "size": "S",
            "price": 1199,
            "description": "Zip-Through hoodie by Strydo in olive. Brushed fleece inside for winter mornings."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "XS",
          "text_so_far": "show me olive hooded sweatshirt up to \u20b91500, XS",
          "filters": {
            "category": "hoodies",
            "colour": "olive",
            "size": "XS",
            "budget_max": 1500
          },
          "candidate_count": 1,
          "confidence": 0.5999,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0677",
            "title": "Urbanyx Fleece Hoodie, Olive",
            "brand": "Urbanyx",
            "category": "hoodies",
            "colour": "olive",
            "size": "XS",
            "price": 1249,
            "description": "Fleece hoodie by Urbanyx in olive. Brushed fleece inside for winter mornings."
          },
          "committed_at_word": null
        }
      ]
    },
    "dev-0010": {
      "id": "dev-0010",
      "title": "Dev Request dev-0010 (late_constraint)",
      "text": "can you find me shirt budget 2,000, extra large, oh, and in blue",
      "tag": "late_constraint",
      "words": [
        "can",
        "you",
        "find",
        "me",
        "shirt",
        "budget",
        "2,000,",
        "extra",
        "large,",
        "oh,",
        "and",
        "in",
        "blue"
      ],
      "total_words": 13,
      "steps": [
        {
          "t": 1,
          "word": "can",
          "text_so_far": "can",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "you",
          "text_so_far": "can you",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0404",
            "title": "Northweft Relaxed Jeans, Blue",
            "brand": "Northweft",
            "category": "jeans",
            "colour": "blue",
            "size": "30",
            "price": 1699,
            "description": "Relaxed jeans by Northweft in blue. Stretch denim that moves with you."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "find",
          "text_so_far": "can you find",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0404",
            "title": "Northweft Relaxed Jeans, Blue",
            "brand": "Northweft",
            "category": "jeans",
            "colour": "blue",
            "size": "30",
            "price": 1699,
            "description": "Relaxed jeans by Northweft in blue. Stretch denim that moves with you."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "me",
          "text_so_far": "can you find me",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0404",
            "title": "Northweft Relaxed Jeans, Blue",
            "brand": "Northweft",
            "category": "jeans",
            "colour": "blue",
            "size": "30",
            "price": 1699,
            "description": "Relaxed jeans by Northweft in blue. Stretch denim that moves with you."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "shirt",
          "text_so_far": "can you find me shirt",
          "filters": {
            "category": "shirts"
          },
          "candidate_count": 80,
          "confidence": 0.0407,
          "hazards": [
            "multiple_candidates: 80 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0312",
            "title": "Tanaro Mandarin Collar Shirt, Navy",
            "brand": "Tanaro",
            "category": "shirts",
            "colour": "navy",
            "size": "S",
            "price": 899,
            "description": "Mandarin Collar shirt by Tanaro in navy. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "budget",
          "text_so_far": "can you find me shirt budget",
          "filters": {
            "category": "shirts"
          },
          "candidate_count": 80,
          "confidence": 0.0359,
          "hazards": [
            "dangling_operator: 'budget'",
            "multiple_candidates: 80 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0312",
            "title": "Tanaro Mandarin Collar Shirt, Navy",
            "brand": "Tanaro",
            "category": "shirts",
            "colour": "navy",
            "size": "S",
            "price": 899,
            "description": "Mandarin Collar shirt by Tanaro in navy. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "2,000,",
          "text_so_far": "can you find me shirt budget 2,000,",
          "filters": {
            "category": "shirts",
            "budget_max": 2000
          },
          "candidate_count": 72,
          "confidence": 0.0282,
          "hazards": [
            "multiple_candidates: 72 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0312",
            "title": "Tanaro Mandarin Collar Shirt, Navy",
            "brand": "Tanaro",
            "category": "shirts",
            "colour": "navy",
            "size": "S",
            "price": 899,
            "description": "Mandarin Collar shirt by Tanaro in navy. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "extra",
          "text_so_far": "can you find me shirt budget 2,000, extra",
          "filters": {
            "category": "shirts",
            "budget_max": 2000
          },
          "candidate_count": 72,
          "confidence": 0.0282,
          "hazards": [
            "multiple_candidates: 72 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0312",
            "title": "Tanaro Mandarin Collar Shirt, Navy",
            "brand": "Tanaro",
            "category": "shirts",
            "colour": "navy",
            "size": "S",
            "price": 899,
            "description": "Mandarin Collar shirt by Tanaro in navy. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "large,",
          "text_so_far": "can you find me shirt budget 2,000, extra large,",
          "filters": {
            "category": "shirts",
            "size": "XL",
            "budget_max": 2000
          },
          "candidate_count": 9,
          "confidence": 0.1038,
          "hazards": [
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0315",
            "title": "Tanaro Mandarin Collar Shirt, Navy",
            "brand": "Tanaro",
            "category": "shirts",
            "colour": "navy",
            "size": "XL",
            "price": 899,
            "description": "Mandarin Collar shirt by Tanaro in navy. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "oh,",
          "text_so_far": "can you find me shirt budget 2,000, extra large, oh,",
          "filters": {
            "category": "shirts",
            "size": "XL",
            "budget_max": 2000
          },
          "candidate_count": 9,
          "confidence": 0.1038,
          "hazards": [
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0315",
            "title": "Tanaro Mandarin Collar Shirt, Navy",
            "brand": "Tanaro",
            "category": "shirts",
            "colour": "navy",
            "size": "XL",
            "price": 899,
            "description": "Mandarin Collar shirt by Tanaro in navy. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 11,
          "word": "and",
          "text_so_far": "can you find me shirt budget 2,000, extra large, oh, and",
          "filters": {
            "category": "shirts",
            "size": "XL",
            "budget_max": 2000
          },
          "candidate_count": 9,
          "confidence": 0.0279,
          "hazards": [
            "marker_in_flight: 'and'",
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0315",
            "title": "Tanaro Mandarin Collar Shirt, Navy",
            "brand": "Tanaro",
            "category": "shirts",
            "colour": "navy",
            "size": "XL",
            "price": 899,
            "description": "Mandarin Collar shirt by Tanaro in navy. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 12,
          "word": "in",
          "text_so_far": "can you find me shirt budget 2,000, extra large, oh, and in",
          "filters": {
            "category": "shirts",
            "size": "XL",
            "budget_max": 2000
          },
          "candidate_count": 9,
          "confidence": 0.1311,
          "hazards": [
            "multiple_candidates: 9 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0315",
            "title": "Tanaro Mandarin Collar Shirt, Navy",
            "brand": "Tanaro",
            "category": "shirts",
            "colour": "navy",
            "size": "XL",
            "price": 899,
            "description": "Mandarin Collar shirt by Tanaro in navy. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 13,
          "word": "blue",
          "text_so_far": "can you find me shirt budget 2,000, extra large, oh, and in blue",
          "filters": {
            "category": "shirts",
            "colour": "blue",
            "size": "XL",
            "budget_max": 2000
          },
          "candidate_count": 1,
          "confidence": 0.8383,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0348",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "XL",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        }
      ]
    },
    "dev-0011": {
      "id": "dev-0011",
      "title": "Dev Request dev-0011 (plain)",
      "text": "I need shirt in blue, from Northweft size L if you have it",
      "tag": "plain",
      "words": [
        "I",
        "need",
        "shirt",
        "in",
        "blue,",
        "from",
        "Northweft",
        "size",
        "L",
        "if",
        "you",
        "have",
        "it"
      ],
      "total_words": 13,
      "steps": [
        {
          "t": 1,
          "word": "I",
          "text_so_far": "I",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0088,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "need",
          "text_so_far": "I need",
          "filters": {},
          "candidate_count": 100,
          "confidence": 0.0156,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0968",
            "title": "Pacevo Corduroy Cap, Navy",
            "brand": "Pacevo",
            "category": "caps",
            "colour": "navy",
            "size": NaN,
            "price": 350,
            "description": "Corduroy cap by Pacevo in navy. Breathable panels."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "shirt",
          "text_so_far": "I need shirt",
          "filters": {
            "category": "shirts"
          },
          "candidate_count": 80,
          "confidence": 0.0359,
          "hazards": [
            "multiple_candidates: 80 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0312",
            "title": "Tanaro Mandarin Collar Shirt, Navy",
            "brand": "Tanaro",
            "category": "shirts",
            "colour": "navy",
            "size": "S",
            "price": 899,
            "description": "Mandarin Collar shirt by Tanaro in navy. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "in",
          "text_so_far": "I need shirt in",
          "filters": {
            "category": "shirts"
          },
          "candidate_count": 80,
          "confidence": 0.0359,
          "hazards": [
            "multiple_candidates: 80 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0312",
            "title": "Tanaro Mandarin Collar Shirt, Navy",
            "brand": "Tanaro",
            "category": "shirts",
            "colour": "navy",
            "size": "S",
            "price": 899,
            "description": "Mandarin Collar shirt by Tanaro in navy. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "blue,",
          "text_so_far": "I need shirt in blue,",
          "filters": {
            "category": "shirts",
            "colour": "blue"
          },
          "candidate_count": 7,
          "confidence": 0.1476,
          "hazards": [
            "multiple_candidates: 7 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0346",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "M",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "from",
          "text_so_far": "I need shirt in blue, from",
          "filters": {
            "category": "shirts",
            "colour": "blue"
          },
          "candidate_count": 7,
          "confidence": 0.1633,
          "hazards": [
            "multiple_candidates: 7 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0346",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "M",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "Northweft",
          "text_so_far": "I need shirt in blue, from Northweft",
          "filters": {
            "category": "shirts",
            "colour": "blue",
            "brand": "Northweft"
          },
          "candidate_count": 3,
          "confidence": 0.2786,
          "hazards": [
            "multiple_candidates: 3 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0346",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "M",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "size",
          "text_so_far": "I need shirt in blue, from Northweft size",
          "filters": {
            "category": "shirts",
            "colour": "blue",
            "brand": "Northweft"
          },
          "candidate_count": 3,
          "confidence": 0.2269,
          "hazards": [
            "dangling_operator: 'size'",
            "multiple_candidates: 3 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0346",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "M",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 9,
          "word": "L",
          "text_so_far": "I need shirt in blue, from Northweft size L",
          "filters": {
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "brand": "Northweft"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0347",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": null
        },
        {
          "t": 10,
          "word": "if",
          "text_so_far": "I need shirt in blue, from Northweft size L if",
          "filters": {
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "brand": "Northweft"
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": true,
          "committed_product": {
            "product_id": "P0347",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "top_candidate": {
            "product_id": "P0347",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": 10
        },
        {
          "t": 11,
          "word": "you",
          "text_so_far": "I need shirt in blue, from Northweft size L if you",
          "filters": {
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "brand": "Northweft"
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0347",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "top_candidate": {
            "product_id": "P0347",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": 10
        },
        {
          "t": 12,
          "word": "have",
          "text_so_far": "I need shirt in blue, from Northweft size L if you have",
          "filters": {
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "brand": "Northweft"
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0347",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "top_candidate": {
            "product_id": "P0347",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": 10
        },
        {
          "t": 13,
          "word": "it",
          "text_so_far": "I need shirt in blue, from Northweft size L if you have it",
          "filters": {
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "brand": "Northweft"
          },
          "candidate_count": 1,
          "confidence": 1.0,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": true,
          "just_committed": false,
          "committed_product": {
            "product_id": "P0347",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "top_candidate": {
            "product_id": "P0347",
            "title": "Northweft Corduroy Shirt, Blue",
            "brand": "Northweft",
            "category": "shirts",
            "colour": "blue",
            "size": "L",
            "price": 1699,
            "description": "Corduroy shirt by Northweft in blue. Smart enough for office, easy enough for weekends."
          },
          "committed_at_word": 10
        }
      ]
    },
    "dev-0012": {
      "id": "dev-0012",
      "title": "Dev Request dev-0012 (late_constraint)",
      "text": "Strydo runners size 11 UK, and in blue",
      "tag": "late_constraint",
      "words": [
        "Strydo",
        "runners",
        "size",
        "11",
        "UK,",
        "and",
        "in",
        "blue"
      ],
      "total_words": 8,
      "steps": [
        {
          "t": 1,
          "word": "Strydo",
          "text_so_far": "Strydo",
          "filters": {
            "brand": "Strydo"
          },
          "candidate_count": 100,
          "confidence": 0.0156,
          "hazards": [
            "multiple_candidates: 100 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0940",
            "title": "Strydo Running Cap, Black",
            "brand": "Strydo",
            "category": "caps",
            "colour": "black",
            "size": NaN,
            "price": 499,
            "description": "Running cap by Strydo in black. Adjustable strap, one size fits most."
          },
          "committed_at_word": null
        },
        {
          "t": 2,
          "word": "runners",
          "text_so_far": "Strydo runners",
          "filters": {
            "category": "running shoes",
            "brand": "Strydo"
          },
          "candidate_count": 33,
          "confidence": 0.077,
          "hazards": [
            "multiple_candidates: 33 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0065",
            "title": "Strydo Strata Running Shoes, White",
            "brand": "Strydo",
            "category": "running shoes",
            "colour": "white",
            "size": "8",
            "price": 2199,
            "description": "Strata running shoes by Strydo in white. Light, breathable upper for tempo days."
          },
          "committed_at_word": null
        },
        {
          "t": 3,
          "word": "size",
          "text_so_far": "Strydo runners size",
          "filters": {
            "category": "running shoes",
            "brand": "Strydo"
          },
          "candidate_count": 33,
          "confidence": 0.0407,
          "hazards": [
            "dangling_operator: 'size'",
            "multiple_candidates: 33 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0065",
            "title": "Strydo Strata Running Shoes, White",
            "brand": "Strydo",
            "category": "running shoes",
            "colour": "white",
            "size": "8",
            "price": 2199,
            "description": "Strata running shoes by Strydo in white. Light, breathable upper for tempo days."
          },
          "committed_at_word": null
        },
        {
          "t": 4,
          "word": "11",
          "text_so_far": "Strydo runners size 11",
          "filters": {
            "category": "running shoes",
            "size": "11",
            "brand": "Strydo"
          },
          "candidate_count": 4,
          "confidence": 0.2246,
          "hazards": [
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0030",
            "title": "Strydo Comet Running Shoes, Red",
            "brand": "Strydo",
            "category": "running shoes",
            "colour": "red",
            "size": "11",
            "price": 5399,
            "description": "Comet running shoes by Strydo in red. Light, breathable upper for tempo days."
          },
          "committed_at_word": null
        },
        {
          "t": 5,
          "word": "UK,",
          "text_so_far": "Strydo runners size 11 UK,",
          "filters": {
            "category": "running shoes",
            "size": "11",
            "brand": "Strydo"
          },
          "candidate_count": 4,
          "confidence": 0.2613,
          "hazards": [
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0030",
            "title": "Strydo Comet Running Shoes, Red",
            "brand": "Strydo",
            "category": "running shoes",
            "colour": "red",
            "size": "11",
            "price": 5399,
            "description": "Comet running shoes by Strydo in red. Light, breathable upper for tempo days."
          },
          "committed_at_word": null
        },
        {
          "t": 6,
          "word": "and",
          "text_so_far": "Strydo runners size 11 UK, and",
          "filters": {
            "category": "running shoes",
            "size": "11",
            "brand": "Strydo"
          },
          "candidate_count": 4,
          "confidence": 0.0611,
          "hazards": [
            "marker_in_flight: 'and'",
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0009",
            "title": "Strydo Surge 5 Running Shoes, Navy",
            "brand": "Strydo",
            "category": "running shoes",
            "colour": "navy",
            "size": "11",
            "price": 7599,
            "description": "Surge running shoes by Strydo in navy. Grippy outsole for wet roads and park trails."
          },
          "committed_at_word": null
        },
        {
          "t": 7,
          "word": "in",
          "text_so_far": "Strydo runners size 11 UK, and in",
          "filters": {
            "category": "running shoes",
            "size": "11",
            "brand": "Strydo"
          },
          "candidate_count": 4,
          "confidence": 0.2874,
          "hazards": [
            "multiple_candidates: 4 products match active filters"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0009",
            "title": "Strydo Surge 5 Running Shoes, Navy",
            "brand": "Strydo",
            "category": "running shoes",
            "colour": "navy",
            "size": "11",
            "price": 7599,
            "description": "Surge running shoes by Strydo in navy. Grippy outsole for wet roads and park trails."
          },
          "committed_at_word": null
        },
        {
          "t": 8,
          "word": "blue",
          "text_so_far": "Strydo runners size 11 UK, and in blue",
          "filters": {
            "category": "running shoes",
            "colour": "blue",
            "size": "11",
            "brand": "Strydo"
          },
          "candidate_count": 1,
          "confidence": 0.9665,
          "hazards": [
            "pre_closure_correction_plausible: utterance has not entered conversational closure"
          ],
          "is_committed": false,
          "just_committed": false,
          "committed_product": null,
          "top_candidate": {
            "product_id": "P0040",
            "title": "Strydo Comet Running Shoes, Blue",
            "brand": "Strydo",
            "category": "running shoes",
            "colour": "blue",
            "size": "11",
            "price": 5399,
            "description": "Comet running shoes by Strydo in blue. Light, breathable upper for tempo days."
          },
          "committed_at_word": null
        }
      ]
    }
  }
};\n