# OpenTable Scraper API

Scrape OpenTable with a JSON API. This repo has working Python examples for DataGuru's OpenTable scraper APIs: OpenTable Restaurant Details and OpenTable Restaurant Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0047 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## OpenTable APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [OpenTable Restaurant Details](#opentable-restaurant-details) | Get an OpenTable restaurant from its URL, including cuisine, price band, detailed diner ratings, review summary, recent reviews, address and coordinates, contact details, hours, dress code, amenities, menus, experiences, popular dishes, photos, private dining and FAQs. | $0.0047 | [https://dataguru.cc/apis/opentable-restaurant-details/](https://dataguru.cc/apis/opentable-restaurant-details/) |
| [OpenTable Restaurant Search](#opentable-restaurant-search) | Search OpenTable restaurants by cuisine, name or keyword in a city and get matching restaurants with cuisine, price band, diner ratings, review counts, neighborhood, address, coordinates, phone, photos and takeout options. | $0.0059 | [https://dataguru.cc/apis/opentable-restaurant-search/](https://dataguru.cc/apis/opentable-restaurant-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/opentable-scraper-api.git
cd opentable-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py opentable-restaurant-details
```

## Examples

Every example covers all 2 OpenTable APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O opentable.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### OpenTable Restaurant Details

Get an OpenTable restaurant from its URL, including cuisine, price band, detailed diner ratings, review summary, recent reviews, address and coordinates, contact details, hours, dress code, amenities, menus, experiences, popular dishes, photos, private dining and FAQs.

- Endpoint: `POST https://api.dataguru.cc/api/v1/opentable/restaurants/details`
- Price: $0.0047 per successful request ($4.70 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/opentable-restaurant-details/
- Documentation: https://dataguru.cc/documentation/opentable-restaurant-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `restaurant_url` | string | yes | Full OpenTable restaurant URL (e.g. https://www.opentable.com/r/the-original-ivy-west-end-london). |

**Response fields:** `restaurant_id`, `name`, `url`, `permanently_closed`, `cuisine`, `cuisines`, `dining_style`, `price_band`, `price_level`, `currency_symbol`, `description`, `review_summary`, `rating`, `ratings`, `rating_distribution`, `rated_review_count`, `review_count`, `recent_bookings`, `review_tags`, `awards`, `address`, `neighborhood`, `metro`, `cross_street`, `latitude`, `longitude`, `time_zone`, `phone`, `website`, `facebook_url`, `hours`, `dress_code`, `parking`, `parking_details`, `public_transit`, `executive_chef`, `entertainment`, `catering`, `amenities`, `payment_options`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/opentable/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://www.opentable.com/r/the-original-ivy-west-end-london"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "restaurant_id": 98928,
  "name": "The Original Ivy, West End",
  "url": "https://www.opentable.com/r/the-original-ivy-west-end-london",
  "permanently_closed": false,
  "cuisine": "British",
  "cuisines": [
    "British",
    "Breakfast"
  ],
  "dining_style": "Casual Elegant",
  "price_band": "£25 and under",
  "price_level": 2,
  "currency_symbol": "£",
  "description": "The Original Ivy restaurant in the West End, Covent Garden, London, is a British institution that serves classic British dishes with a private room for hire.",
  "review_summary": "The Original Ivy in West End exudes historic charm, offering \"fantastic first class dining in a historical location.\" Guests rave about the \"beautiful atmosphere, great service, and fantastic food.\" Highlights include \"excellent service\" and \"delicious food,\" making it a \"special place\" for memorable occasions. The staff are noted for being \"attentive without being intrusive,\" ensuring a…",
  "rating": 4.4,
  "ratings": {
    "overall": 4.4,
    "food": 4.5,
    "service": 4.4,
    "ambience": 4.5,
    "value": 4.1,
    "noise": 3.0
  },
  "rating_distribution": {
    "5": 1640,
    "4": 396,
    "3": 240,
    "2": 95,
    "1": 77
  },
  "rated_review_count": 2448,
  "review_count": 7158,
  "recent_bookings": 116,
  "review_tags": [
    "Good for special occasions",
    "Charming",
    "Great for fine wines"
  ],
  "awards": [],
  "address": {
    "full": "1-5 West Street, London, WC2H 9NQ, United Kingdom",
    "line1": "1-5 West Street",
    "line2": "",
    "city": "London",
    "state": "",
    "postal_code": "WC2H 9NQ",
    "country": "United Kingdom"
  },
  "neighborhood": "Covent Garden",
  "metro": "London",
  "cross_street": "",
  "latitude": 51.512802,
  "longitude": -0.128012,
  "time_zone": "BST",
  "phone": "+1 555-0100",
  "website": "https://ivycollection.com/restaurants/the-ivy-west-street/",
  "facebook_url": "http://www.facebook.com/TheIvyWestSt/?fref=ts",
  "hours": [
    "Mon, Wed 11:30–00:00",
    "Tue, Sun 11:30–01:00",
    "Thu–Sat 09:00–01:00"
  ],
  "dress_code": "Smart Casual",
  "parking": "None",
  "parking_details": "Our nearest parking is the Q-Park, Chinatown on Newport Place. WC2H 7PU (3 minutes’ walk from the restaurant).",
  "public_transit": "The nearest tube station is Leicester Square.\nLeave by Exit 3 and turn right. Walk up Charing Cross Road and take the 2nd turning on your right into Litchfield Street. The entrance to the restaurant is around the left hand corner on West Street, opposite St Martin's Theatre.",
  "executive_chef": "Patrizio Petrucci",
  "entertainment": "",
  "catering": "",
  "amenities": [
    "Banquet",
    "Bar/Lounge",
    "Beer",
    "Cocktails",
    "Counter Seating"
  ],
  "payment_options": [
    "AMEX",
    "Mastercard",
    "Visa"
  ],
  "outdoor_seating": false,
  "bar_seating": false,
  "max_party_size": 8,
  "booking_window_days": 90,
  "takeout": false,
  "order_online_url": "",
  "delivery_partners": [],
  "private_dining": {
    "available": true,
    "description": "Established in the heart of Theatre Land in London’s Covent Garden, The Ivy’s restaurant and private dining room are the epitome of glamour with iconic shimmering Central Dining Bar, signature harlequin stained-glass windows, oak panelling and striking contemporary art collection.",
    "phone": "+1 555-0100",
    "largest_capacity": 100,
    "rooms": [
      {
        "name": "The Private Room",
        "description": "The Private Room is a private-dining jewel in The Ivy’s crown. It boasts a stunning bespoke bar and an incredible collection of contemporary art that sits alongside the signature harlequin stained-glass windows and oak panelling. It creates an irresistibly elegant and alluring space, full of possibility. Whether a book launch, landmark celebration or cocktail party, The Private Room accommodates…",
        "max_capacity": null
      }
    ]
  },
  "profile_photo": "https://resizer.otstatic.com/v4/photos/98912493-1?width=640&height=640",
  "photos": [
    {
      "url": "https://resizer.otstatic.com/v3/photos/98912493-1",
      "category": "other",
      "source": "Yext",
      "width": 2005,
      "height": 1337
    },
    {
      "url": "https://resizer.otstatic.com/v3/photos/53579255-2",
      "category": "interior",
      "source": "Restaurant",
      "width": 4928,
      "height": 3280
    },
    {
      "url": "https://resizer.otstatic.com/v3/photos/94757694-2",
      "category": "interior",
      "source": "Restaurant",
      "width": 3600,
      "height": 2400
    }
  ],
  "photo_count": 2024,
  "popular_dishes": [
    {
      "name": "Steak tartare",
      "description": "Egg yolk capers cornichons shallots and toasted sourdough or gluten free toast",
      "review_count": 10,
      "photo": "https://resizer.otstatic.com/v4/photos/90032718-1?width=320&height=320"
    },
    {
      "name": "Beef Wellington (for two)",
      "description": "truffled mash green beans and red wine sauce (Cooking time 45 minutes)",
      "review_count": 9,
      "photo": "https://resizer.otstatic.com/v4/photos/91470146-1?width=320&height=320"
    },
    {
      "name": "Minute Steak",
      "description": "Thinly-beaten steak with peppercorn sauce onions thick cut chips and watercress (495 supplement)",
      "review_count": 6,
      "photo": ""
    }
  ],
  "experiences": [
    {
      "experience_id": 774693,
      "name": "New Year's Eve Set Dinner Menu",
      "type": "Set menu",
      "description": "£120 for a three-course menu, with Champagne on arrival. Ring in the New Year at The Ivy and make this New Year's Eve one to remember - soak up the glamour as the countdown to midnight builds, surrounded by the people who matter most.\nThis is more than a celebration. It's an evening of taste, tradition, and timeless style, wrapped in the sparkle only New Year's Eve can bring. A deposit of £20 per…",
      "price_from": 20.0,
      "currency": "GBP",
      "price_type": "per person",
      "start_date": "2026-12-31",
      "end_date": "2026-12-31",
      "bookable": true,
      "sold_out": false
    },
    {
      "experience_id": 799473,
      "name": "Festive Set Menu",
      "type": "Set menu",
      "description": "Celebrate the magic of Christmas with our Festive Set Menu. Join us at The Original Ivy for a deliciously festive occasion, perfect for creating new holiday traditions. Our beautifully curated Set Menu is available at £65 for two-courses and £75 for three-courses and includes an Ivy Christmas Cracker, a side, tea or coffee. The Festive set menu features seasonal favourites, indulgent treats, and…",
      "price_from": 65.0,
      "currency": "GBP",
      "price_type": "per person",
      "start_date": "2026-11-04",
      "end_date": "2026-12-29",
      "bookable": true,
      "sold_out": false
    },
    {
      "experience_id": 834979,
      "name": "Festive Group Menu",
      "type": "Set menu",
      "description": "£65 for two courses, £75 for three courses.\nCelebrate the magic of Christmas with our beautifully curated Festive Set Menu, complete with The Ivy Christmas cracker, a side, and tea or coffee — perfect for creating new holiday traditions.\nJoin us at The Ivy for a deliciously festive occasion, where the Festive Set Menu features seasonal favourites, indulgent treats, and a touch of The Ivy sparkle…",
      "price_from": 10.0,
      "currency": "GBP",
      "price_type": "per person",
      "start_date": "2026-11-04",
      "end_date": "2026-12-29",
      "bookable": true,
      "sold_out": false
    }
  ],
  "menus": [
    {
      "title": "Festive A La Carte",
      "currency": "GBP",
      "sections": [
        {
          "title": "Starters",
          "description": "",
          "items": [
            {
              "name": "Butternut squash soup",
              "description": "roasted chestnuts, wild mushrooms, mascarpone and Greek cress",
              "price": 10.5
            },
            {
              "name": "Tempura nobashi prawns",
              "description": "wasabi mayonnaise, charred lime, citrus-pickled mooli and coriander cress",
              "price": 15.95
            }
          ]
        },
        {
          "title": "Mains",
          "description": "",
          "items": [
            {
              "name": "Miso aubergine",
              "description": "red pepper tapenade, rose harissa couscous and coconut yoghurt",
              "price": 24.25
            },
            {
              "name": "Truffle-stuffed chicken breast",
              "description": "wild mushrooms, celeriac purée, watercress and chicken jus",
              "price": 22.95
            }
          ]
        }
      ]
    },
    {
      "title": "Festive Set Menu",
      "currency": "GBP",
      "sections": [
        {
          "title": "Festive Set Menu",
          "description": "",
          "items": [
            {
              "name": "Truffle arancini",
              "description": "Fried Arborio rice balls with truffle cheese",
              "price": 8.75
            },
            {
              "name": "Caviar and crisps",
              "description": "Imperial caviar, golden potatoes, sour cream, Parmesan and chives",
              "price": 27.5
            }
          ]
        },
        {
          "title": "Sides",
          "description": "Please choose one of the following sides:",
          "items": [
            {
              "name": "Brussels sprouts",
              "description": "Chestnuts and cranberries",
              "price": null
            },
            {
              "name": "Pigs in blankets",
              "description": "",
              "price": 6.95
            }
          ]
        }
      ]
    }
  ],
  "reviews": [
    {
      "review_id": "OT-98928-2110432571-370062267077",
      "text": "Ideal for a special dinner before seeing a show or for a special occasion, price for everyday dining",
      "rating": 4.0,
      "food": 4.0,
      "service": 4.0,
      "ambience": 4.0,
      "value": 3.0,
      "noise": "Energetic",
      "author": "Joanne",
      "author_metro": "Buckinghamshire",
      "author_review_count": 0,
      "submitted_at": "2026-12-15T12:09:13Z",
      "dined_at": "2026-12-14T17:30:00+00:00",
      "helpful_votes": 0,
      "restaurant_reply": "",
      "photos": []
    },
    {
      "review_id": "OT-98928-2110435263-310103881051",
      "text": "We had a very enjoyable evening. Ages in our party ranged from 12 to 84 years.",
      "rating": 5.0,
      "food": 5.0,
      "service": 5.0,
      "ambience": 5.0,
      "value": 4.0,
      "noise": "Moderate",
      "author": "Mark",
      "author_metro": "London",
      "author_review_count": 1,
      "submitted_at": "2026-12-14T19:53:59Z",
      "dined_at": "2026-12-13T18:00:00+00:00",
      "helpful_votes": 0,
      "restaurant_reply": "",
      "photos": []
    },
    {
      "review_id": "OT-98928-2110436238-340057471774",
      "text": "Lovely experience and festive pudding and cocktail lovely",
      "rating": 5.0,
      "food": 5.0,
      "service": 5.0,
      "ambience": 5.0,
      "value": 5.0,
      "noise": "Moderate",
      "author": "Natalie",
      "author_metro": "London",
      "author_review_count": 1,
      "submitted_at": "2026-12-14T12:37:03Z",
      "dined_at": "2026-12-13T17:00:00+00:00",
      "helpful_votes": 0,
      "restaurant_reply": "",
      "photos": [
        "https://resizer.otstatic.com/v4/photos/99603560-1?width=752&height=752",
        "https://resizer.otstatic.com/v4/photos/99603559-1?width=752&height=752"
      ]
    }
  ],
  "faqs": [
    {
      "question": "What is this restaurant's stand-out or favorite dish?",
      "answer": "The shepherd’s pie is a recurring favourite, several guests praise it and it appears on the menu as the Festive shepherd’s pie."
    },
    {
      "question": "Does this restaurant serve alcohol?",
      "answer": "Yes, The Original Ivy serves alcohol: the menu lists cocktails (for example the Bear Paloma £12.95) and sparkling wine by the glass (Laurent‑Perrier La Cuvée £18.50), and guests praise its cocktails and wine list."
    },
    {
      "question": "Does this restaurant have outdoor seating?",
      "answer": "Yes, guests have dined on the attractive front patio, enjoying warm-weather meals there."
    }
  ],
  "featured_in": [
    {
      "title": "Restaurant review: The Original Ivy, West End",
      "url": "https://www.thelondoneconomic.com/food-drink/restaurant-review-the-original-ivy-west-end-400860",
      "summary": "The review praises the restaurant’s lively, elegant dining room, attentive service and classic dishes, including crispy duck salad, shepherd’s pie and Rhum Au Baba. Despite slow dessert service, the reviewer says it is a must-visit and felt very well looked after."
    }
  ],
  "time_taken": 5.99,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "OpenTable Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### OpenTable Restaurant Search

Search OpenTable restaurants by cuisine, name or keyword in a city and get matching restaurants with cuisine, price band, diner ratings, review counts, neighborhood, address, coordinates, phone, photos and takeout options.

- Endpoint: `POST https://api.dataguru.cc/api/v1/opentable/restaurants/search`
- Price: $0.0059 per request ($5.90 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/opentable-restaurant-search/
- Documentation: https://dataguru.cc/documentation/opentable-restaurant-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `50`. |
| `query` | string | yes | What to search for, including the city, e.g. "italian new york", "steakhouse chicago" or "London". |

**Response fields:** `query`, `keywords`, `metro_id`, `search_latitude`, `search_longitude`, `total_results`, `count`, `search_url`, `restaurants`, `time_taken`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/opentable/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "italian new york"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "sushi san francisco",
  "keywords": "sushi",
  "metro_id": 4,
  "search_latitude": 37.7829745,
  "search_longitude": -122.4182459,
  "total_results": 86,
  "count": 50,
  "search_url": "https://www.opentable.com/s?term=sushi+san+francisco",
  "restaurants": [
    {
      "restaurant_id": 108919,
      "name": "Roka Akor - San Francisco",
      "url": "https://www.opentable.com/r/roka-akor-san-francisco",
      "cuisine": "Steakhouse",
      "dining_style": "Casual Elegant",
      "price_band": "$50 and over",
      "price_level": 4,
      "currency_symbol": "$",
      "rating": 4.7,
      "review_count": 2549,
      "recent_bookings": 71,
      "neighborhood": "Financial District / Embarcadero",
      "address": {
        "full": "801 Montgomery Street, San Francisco, CA 94133",
        "line1": "801 Montgomery Street",
        "line2": "",
        "city": "San Francisco",
        "state": "CA",
        "postal_code": "94133",
        "country": ""
      },
      "latitude": 37.7965511,
      "longitude": -122.4038752,
      "phone": "+1 555-0100",
      "description": "Roka Akor is a premier steakhouse serving the finest steak, seafood, and sushi. Renowned for our exquisite Japanese Wagyu and Certified Kobe Beef, we are part of an elite group of fewer than 40 restaurants in the U.S. licensed to serve this coveted delicacy. All of our meats and vegetables are expertly grilled to perfection over an Open Flame Charcoal Robata Grill. Elevate your dining experience…",
      "review_highlight": "The Omakase experience for two was excellent. all of the preparations were elegant.",
      "photos": [
        "https://resizer.otstatic.com/v4/photos/67409004-3?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69245138-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69245146-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69245151-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69245143-2?width=640&height=360"
      ],
      "outdoor_seating": true,
      "bar_seating": true,
      "max_party_size": 8,
      "private_dining": true,
      "takeout": true,
      "order_online_url": "https://www.doordash.com/store/roka-akor-san-francisco-3307/",
      "delivery_partners": [
        {
          "name": "Uber Eats",
          "url": "https://ubertrk.com/c/2606859/811249/5714?prodsku=68b4763e-e2e3-40e3-beee-7477dfab1831&u=https%3A%2F%2Fwww.ubereats.com%2Fstore%2Froka-akor-san-francisco%2FaLR2PuLjQOO-7nR336sYMQ%3Futm_campaign%3DCM2087649-affiliates-impactradius_1_-99_US-National_e_all_acq_cpa_en-us_%7Birmpname%7D_click-%7Bclickid%7D&intsrc=CATF_5854"
        }
      ],
      "awards": [],
      "offers": [],
      "just_added": false,
      "position": 3
    },
    {
      "restaurant_id": 212743,
      "name": "Okane",
      "url": "https://www.opentable.com/okane",
      "cuisine": "Japanese",
      "dining_style": "Casual Dining",
      "price_band": "$30 and under",
      "price_level": 2,
      "currency_symbol": "$",
      "rating": 4.6,
      "review_count": 565,
      "recent_bookings": 15,
      "neighborhood": "SOMA",
      "address": {
        "full": "669 Townsend Street, San Francisco, CA 94103",
        "line1": "669 Townsend Street",
        "line2": "",
        "city": "San Francisco",
        "state": "CA",
        "postal_code": "94103",
        "country": ""
      },
      "latitude": 37.770498,
      "longitude": -122.4029764,
      "phone": "+1 555-0100",
      "description": "Okane specializes in izakaya and sushi, providing the Bay Area with an engaging new dining and drinking option that affords guests one of the City’s most authentic Japanese izakaya experiences with an emphasis on traditional dishes.",
      "review_highlight": "The same fantastic atmosphere and excellent food quality I have come to expect with exceptional service that never ceases to rise to new levels. ￼",
      "photos": [
        "https://resizer.otstatic.com/v4/photos/69516734-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/26434411-5?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69516763-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69516762-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/52971821-2?width=640&height=360"
      ],
      "outdoor_seating": false,
      "bar_seating": false,
      "max_party_size": 8,
      "private_dining": false,
      "takeout": false,
      "order_online_url": "",
      "delivery_partners": [],
      "awards": [
        "MICHELIN",
        "MICHELIN"
      ],
      "offers": [],
      "just_added": false,
      "position": 24
    },
    {
      "restaurant_id": 212161,
      "name": "Hana Japan Steak & Seafood - Berkeley",
      "url": "https://www.opentable.com/hana-japan-steak-seafood-berkeley",
      "cuisine": "Japanese (Hibachi)",
      "dining_style": "Casual Dining",
      "price_band": "$31 to $50",
      "price_level": 3,
      "currency_symbol": "$",
      "rating": 4.5,
      "review_count": 535,
      "recent_bookings": 12,
      "neighborhood": "Berkeley",
      "address": {
        "full": "235 University Avenue, Berkeley Marina, Berkeley, CA 94710",
        "line1": "235 University Avenue",
        "line2": "Berkeley Marina",
        "city": "Berkeley",
        "state": "CA",
        "postal_code": "94710",
        "country": ""
      },
      "latitude": 37.864191,
      "longitude": -122.3133484,
      "phone": "+1 555-0100",
      "description": "A local family-owned favorite since 1978, Hana Japan Steak & Seafood in Berkeley brings together fire, flavor, and a chef-led hibachi experience that makes dinner feel like a celebration. Every reservation is for our interactive teppanyaki tables, where skilled chefs cook steak, seafood, chicken, and vegetables in front of you with showmanship and crowd-favorite moments like the onion…",
      "review_highlight": "It was a great Birthday experience and shout out to the chef he was amazing",
      "photos": [
        "https://resizer.otstatic.com/v4/photos/62515928-4?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/26595815-3?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69136492-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/52961897-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69136523-2?width=640&height=360"
      ],
      "outdoor_seating": false,
      "bar_seating": true,
      "max_party_size": 24,
      "private_dining": false,
      "takeout": true,
      "order_online_url": "https://order.toasttab.com/online/hana-japan-berkeley-235-university-avenue",
      "delivery_partners": [
        {
          "name": "Uber Eats",
          "url": "https://ubertrk.com/c/2606859/811249/5714?prodsku=5ce26891-dbf7-47db-8d24-2b04a2a0b128&u=https%3A%2F%2Fwww.ubereats.com%2Fsan-francisco%2Ffood-delivery%2Fhana-japan-steak-%2526-seafood%2FXOJokdv3R9uNJCsEoqCxKA%2F%3Futm_campaign%3Daffiliate-ir-%7Birmpname%7D_1_-99_national_e_all_acq_cpa_en_click-%7Bclickid%7D&intsrc=CATF_5854"
        }
      ],
      "awards": [],
      "offers": [],
      "just_added": false,
      "position": 45
    }
  ],
  "time_taken": 8.45,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "OpenTable Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
