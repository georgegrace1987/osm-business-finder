from typing import Dict
from typing import Optional

from sqlalchemy.orm import Session

from app.models.classification_mapping import (
    ClassificationMapping
)


class BusinessClassifier:
    """
    Converts OSM tags into business classifications.
    """

    DEFAULT_MAPPING = {
        # --- Food & Dining ---
        ("amenity", "restaurant"): "Restaurant",
        ("amenity", "cafe"): "Cafe",
        ("amenity", "bar"): "Bar",
        ("amenity", "fast_food"): "Restaurant",
        ("amenity", "food_court"): "Restaurant",
        ("amenity", "pub"): "Bar",
        ("amenity", "biergarten"): "Bar",
        ("amenity", "nightclub"): "Nightclub",
        ("amenity", "ice_cream"): "Ice Cream Shop",
        ("amenity", "bakery"): "Bakery",
        ("shop", "bakery"): "Bakery",
        ("shop", "butcher"): "Butcher Shop",
        ("shop", "seafood"): "Seafood Market",
        ("shop", "cheese"): "Cheese Shop",
        ("shop", "chocolate"): "Chocolate Shop",
        ("shop", "coffee"): "Coffee Shop",
        ("shop", "tea"): "Tea Shop",
        ("shop", "wine"): "Wine Shop",
        ("shop", "alcohol"): "Liquor Store",
        ("shop", "beverages"): "Beverage Store",
        ("shop", "deli"): "Deli",
        ("shop", "confectionery"): "Candy Store",

        # --- Healthcare ---
        ("amenity", "clinic"): "Clinic",
        ("amenity", "dentist"): "Dentist",
        ("amenity", "doctors"): "Doctor",
        ("amenity", "hospital"): "Hospital",
        ("amenity", "pharmacy"): "Pharmacy",
        ("amenity", "veterinary"): "Veterinary Clinic",
        ("shop", "optician"): "Optician",
        ("shop", "hearing_aids"): "Hearing Aid Store",
        ("shop", "medical_supply"): "Medical Supply Store",
        ("shop", "herbalist"): "Herbal Medicine Store",
        ("office", "physiotherapist"): "Physiotherapist",
        ("office", "therapist"): "Therapist",
        ("office", "psychotherapist"): "Psychotherapist",

        # --- Retail - Clothing & Accessories ---
        ("shop", "tailor"): "Tailor",
        ("shop", "clothes"): "Clothing Store",
        ("shop", "shoes"): "Shoe Store",
        ("shop", "jewelry"): "Jewelry Store",
        ("shop", "watches"): "Watch Store",
        ("shop", "bags"): "Bag Store",
        ("shop", "leather"): "Leather Goods Store",
        ("shop", "accessories"): "Accessory Store",
        ("craft", "fashion_designer"): "Fashion Designer",
        ("shop", "fabric"): "Fabric Store",
        ("shop", "sewing"): "Sewing Supply Store",
        ("shop", "yarn"): "Yarn Store",

        # --- Retail - General & Convenience ---
        ("shop", "stationery"): "Stationery Store",
        ("shop", "convenience"): "General Store",
        ("shop", "supermarket"): "Grocery Store",
        ("shop", "grocery"): "Grocery Store",
        ("shop", "mini_market"): "Mini Market",
        ("shop", "wholesale"): "Wholesale Store",
        ("shop", "variety_store"): "Variety Store",
        ("shop", "department_store"): "Department Store",
        ("shop", "mall"): "Shopping Mall",
        ("shop", "general"): "General Store",
        ("shop", "kiosk"): "Kiosk",
        ("shop", "newsagent"): "Newsstand",

        # --- Retail - Electronics & Technology ---
        ("shop", "electronics"): "Electronics Store",
        ("shop", "computers"): "Computer Store",
        ("shop", "mobile_phone"): "Mobile Phone Store",
        ("shop", "hifi"): "Audio Equipment Store",
        ("shop", "video"): "Video Store",
        ("shop", "photo"): "Camera Store",
        ("shop", "printer_ink"): "Printer Supply Store",
        ("shop", "vacuum_cleaner"): "Appliance Store",

        # --- Retail - Home & Garden ---
        ("shop", "furniture"): "Furniture Store",
        ("shop", "hardware"): "Hardware Store",
        ("shop", "garden_centre"): "Garden Center",
        ("shop", "doityourself"): "DIY Store",
        ("shop", "home_improvement"): "Home Improvement Store",
        ("shop", "interior_decoration"): "Interior Decoration Store",
        ("shop", "kitchen"): "Kitchen Supply Store",
        ("shop", "bathroom_furnishing"): "Bathroom Supply Store",
        ("shop", "curtain"): "Curtain Store",
        ("shop", "flooring"): "Flooring Store",
        ("shop", "lighting"): "Lighting Store",
        ("shop", "paint"): "Paint Store",
        ("shop", "tiles"): "Tile Store",
        ("shop", "bed"): "Bedding Store",
        ("shop", "candles"): "Candle Store",
        ("shop", "antiques"): "Antique Store",
        ("shop", "second_hand"): "Thrift Store",
        ("shop", "charity"): "Thrift Store",
        ("shop", "houseware"): "Houseware Store",
        ("shop", "household_linen"): "Household Linen Store",

        # --- Retail - Beauty & Personal Care ---
        ("shop", "beauty"): "Beauty Supply Store",
        ("shop", "cosmetics"): "Cosmetics Store",
        ("shop", "perfumery"): "Perfume Store",
        ("shop", "hairdresser"): "Hair Salon",
        ("shop", "barber"): "Barber Shop",
        ("shop", "nail_salon"): "Nail Salon",
        ("shop", "spa"): "Spa",
        ("shop", "massage"): "Massage Parlor",
        ("shop", "tattoo"): "Tattoo Parlor",
        ("shop", "piercing"): "Piercing Studio",
        ("shop", "wigs"): "Wig Store",
        ("shop", "soap"): "Soap Store",
        ("shop", "health_food"): "Health Food Store",

        # --- Automotive ---
        ("shop", "car_repair"): "Mechanic",
        ("shop", "car"): "Car Dealership",
        ("shop", "car_parts"): "Auto Parts Store",
        ("shop", "car_wash"): "Car Wash",
        ("shop", "tyres"): "Tire Shop",
        ("shop", "motorcycle"): "Motorcycle Dealership",
        ("shop", "motorcycle_repair"): "Motorcycle Repair",
        ("shop", "bicycle"): "Bicycle Shop",
        ("shop", "bicycle_repair"): "Bicycle Repair",
        ("shop", "gas_station"): "Gas Station",
        ("amenity", "fuel"): "Gas Station",
        ("shop", "charging_station"): "EV Charging Station",

        # --- Professional Services - Office Based ---
        ("office", "architect"): "Architect",
        ("office", "interior_designer"): "Interior Designer",
        ("office", "lawyer"): "Law Firm",
        ("office", "accountant"): "Accounting Firm",
        ("office", "tax_advisor"): "Tax Advisor",
        ("office", "bookkeeper"): "Bookkeeping Service",
        ("office", "insurance"): "Insurance Agency",
        ("office", "real_estate"): "Real Estate Agency",
        ("office", "estate_agent"): "Real Estate Agency",
        ("office", "employment_agency"): "Employment Agency",
        ("office", "recruiter"): "Recruiting Agency",
        ("office", "travel_agent"): "Travel Agency",
        ("office", "tourism_info"): "Tourism Information",
        ("office", "translator"): "Translation Service",
        ("office", "private_investigator"): "Private Investigator",
        ("office", "notary"): "Notary Public",
        ("office", "surveyor"): "Surveyor",
        ("office", "consulting"): "Consulting Firm",
        ("office", "it"): "IT Services",
        ("office", "telecommunication"): "Telecom Services",
        ("office", "marketing"): "Marketing Agency",
        ("office", "advertising"): "Advertising Agency",
        ("office", "graphic_design"): "Graphic Design Studio",
        ("office", "photographer"): "Photography Studio",
        ("office", "video_production"): "Video Production Company",
        ("office", "event_planner"): "Event Planning Service",
        ("office", "catering"): "Catering Service",
        ("office", "security"): "Security Company",
        ("office", "detective"): "Detective Agency",
        ("office", "moving_company"): "Moving Company",
        ("office", "courier"): "Courier Service",
        ("office", "logistics"): "Logistics Company",
        ("office", "shipping"): "Shipping Company",
        ("office", "educational_institution"): "Educational Institution",

        # --- Financial Services ---
        ("amenity", "bank"): "Bank",
        ("amenity", "atm"): "ATM",
        ("office", "financial"): "Financial Services",
        ("office", "investment"): "Investment Firm",
        ("office", "stock_broker"): "Stock Broker",
        ("office", "money_lender"): "Money Lender",
        ("office", "currency_exchange"): "Currency Exchange",
        ("amenity", "money_transfer"): "Money Transfer Service",
        ("office", "payroll"): "Payroll Service",
        ("office", "debt_collection"): "Debt Collection Agency",

        # --- Government & Public Services ---
        ("amenity", "post_office"): "Post Office",
        ("amenity", "police"): "Police Station",
        ("amenity", "fire_station"): "Fire Station",
        ("amenity", "townhall"): "City Hall",
        ("office", "government"): "Government Office",
        ("office", "public_service"): "Public Service Office",
        ("office", "embassy"): "Embassy",
        ("office", "consulate"): "Consulate",
        ("amenity", "community_centre"): "Community Center",
        ("amenity", "social_facility"): "Social Services",
        ("amenity", "social_centre"): "Social Center",

        # --- Education ---
        ("amenity", "school"): "School",
        ("amenity", "kindergarten"): "Kindergarten",
        ("amenity", "university"): "University",
        ("amenity", "college"): "College",
        ("amenity", "library"): "Library",
        ("amenity", "driving_school"): "Driving School",
        ("amenity", "language_school"): "Language School",
        ("amenity", "music_school"): "Music School",
        ("amenity", "dancing_school"): "Dance School",
        ("amenity", "martial_arts"): "Martial Arts School",
        ("amenity", "tutoring"): "Tutoring Center",

        # --- Entertainment & Leisure ---
        ("amenity", "theatre"): "Theater",
        ("amenity", "cinema"): "Movie Theater",
        ("amenity", "casino"): "Casino",
        ("amenity", "gambling"): "Gambling Hall",
        ("amenity", "gaming_arcade"): "Arcade",
        ("amenity", "escape_game"): "Escape Room",
        ("amenity", "bowling_alley"): "Bowling Alley",
        ("amenity", "billiards"): "Billiards Hall",
        ("amenity", "miniature_golf"): "Mini Golf",
        ("amenity", "trampoline"): "Trampoline Park",
        ("leisure", "sports_centre"): "Sports Center",
        ("leisure", "fitness_centre"): "Gym",
        ("leisure", "gym"): "Gym",
        ("amenity", "gym"): "Gym",
        ("leisure", "swimming_pool"): "Swimming Pool",
        ("amenity", "swimming_pool"): "Swimming Pool",
        ("leisure", "park"): "Park",
        ("leisure", "playground"): "Playground",
        ("leisure", "garden"): "Garden",
        ("leisure", "golf_course"): "Golf Course",
        ("leisure", "stadium"): "Stadium",
        ("leisure", "track"): "Race Track",
        ("leisure", "ice_rink"): "Ice Rink",
        ("leisure", "dance"): "Dance Studio",
        ("leisure", "yoga"): "Yoga Studio",
        ("leisure", "pilates"): "Pilates Studio",
        ("leisure", "martial_arts"): "Martial Arts Studio",

        # --- Tourism & Hospitality ---
        ("tourism", "hotel"): "Hotel",
        ("tourism", "motel"): "Motel",
        ("tourism", "hostel"): "Hostel",
        ("tourism", "guest_house"): "Guest House",
        ("tourism", "bed_and_breakfast"): "Bed and Breakfast",
        ("tourism", "camp_site"): "Campground",
        ("tourism", "caravan_site"): "RV Park",
        ("tourism", "chalet"): "Chalet",
        ("tourism", "apartment"): "Vacation Rental",
        ("tourism", "resort"): "Resort",
        ("tourism", "information"): "Tourist Information",
        ("tourism", "museum"): "Museum",
        ("tourism", "gallery"): "Art Gallery",
        ("tourism", "artwork"): "Art Installation",
        ("tourism", "attraction"): "Tourist Attraction",
        ("tourism", "viewpoint"): "Viewpoint",
        ("tourism", "picnic_site"): "Picnic Area",
        ("tourism", "zoo"): "Zoo",
        ("tourism", "aquarium"): "Aquarium",
        ("tourism", "theme_park"): "Theme Park",
        ("tourism", "amusement_ride"): "Amusement Ride",

        # --- Crafts & Trades ---
        ("craft", "carpenter"): "Carpenter",
        ("craft", "plumber"): "Plumber",
        ("craft", "electrician"): "Electrician",
        ("craft", "painter"): "Painter",
        ("craft", "mason"): "Mason",
        ("craft", "roofer"): "Roofer",
        ("craft", "locksmith"): "Locksmith",
        ("craft", "plasterer"): "Plasterer",
        ("craft", "tiler"): "Tiler",
        ("craft", "glazier"): "Glazier",
        ("craft", "handyman"): "Handyman",
        ("craft", "scaffolder"): "Scaffolding Contractor",
        ("craft", "stonemason"): "Stonemason",
        ("craft", "welder"): "Welder",
        ("craft", "metalworker"): "Metalworker",
        ("craft", "blacksmith"): "Blacksmith",
        ("craft", "jeweller"): "Jeweler",
        ("craft", "potter"): "Potter",
        ("craft", "basket_maker"): "Basket Maker",
        ("craft", "clockmaker"): "Clockmaker",
        ("craft", "upholsterer"): "Upholsterer",
        ("craft", "key_cutter"): "Key Cutter",
        ("craft", "shoemaker"): "Shoemaker",
        ("craft", "tailor"): "Tailor",
        ("craft", "dressmaker"): "Dressmaker",
        ("craft", "sailmaker"): "Sailmaker",
        ("craft", "photographer"): "Photographer",
        ("craft", "printer"): "Print Shop",
        ("craft", "signmaker"): "Sign Maker",
        ("craft", "electronics_repair"): "Electronics Repair",
        ("craft", "computer_repair"): "Computer Repair",
        ("craft", "phone_repair"): "Phone Repair",
        ("craft", "watchmaker"): "Watchmaker",
        ("craft", "optician"): "Optician",

        # --- Food Production & Agriculture ---
        ("craft", "brewery"): "Brewery",
        ("craft", "winery"): "Winery",
        ("craft", "distillery"): "Distillery",
        ("craft", "cannery"): "Cannery",
        ("craft", "butcher"): "Butcher",
        ("craft", "baker"): "Baker",
        ("craft", "confectionery"): "Confectioner",
        ("craft", "pasta_maker"): "Pasta Maker",
        ("craft", "chocolate_maker"): "Chocolate Maker",
        ("craft", "ice_cream_maker"): "Ice Cream Maker",
        ("shop", "farm"): "Farm Stand",
        ("shop", "marketplace"): "Marketplace",

        # --- Repair Services ---
        ("shop", "repair"): "Repair Shop",
        ("shop", "electronics_repair"): "Electronics Repair",
        ("shop", "computer_repair"): "Computer Repair",
        ("shop", "mobile_phone_repair"): "Phone Repair",
        ("shop", "shoe_repair"): "Shoe Repair",
        ("shop", "watch_repair"): "Watch Repair",
        ("shop", "jewelry_repair"): "Jewelry Repair",
        ("shop", "clothes_repair"): "Clothing Repair",
        ("shop", "key_cutter"): "Key Cutting Service",
        ("shop", "locksmith"): "Locksmith",
        ("shop", "laundry"): "Laundry",
        ("shop", "dry_cleaning"): "Dry Cleaner",

        # --- Pets & Animals ---
        ("shop", "pet"): "Pet Store",
        ("shop", "animal_feed"): "Animal Feed Store",
        ("shop", "equestrian"): "Equestrian Supply Store",
        ("shop", "aquarium"): "Aquarium Store",
        ("amenity", "animal_boarding"): "Pet Boarding",
        ("amenity", "animal_shelter"): "Animal Shelter",
        ("amenity", "animal_training"): "Pet Training",

        # --- Books, Music & Media ---
        ("shop", "books"): "Bookstore",
        ("shop", "music"): "Music Store",
        ("shop", "musical_instrument"): "Musical Instrument Store",
        ("shop", "video_games"): "Video Game Store",
        ("shop", "board_games"): "Board Game Store",
        ("shop", "comic"): "Comic Book Store",
        ("shop", "art"): "Art Supply Store",
        ("shop", "craft"): "Craft Supply Store",
        ("shop", "copyshop"): "Copy Shop",
        ("shop", "print_shop"): "Print Shop",

        # --- Sports & Outdoors ---
        ("shop", "sports"): "Sporting Goods Store",
        ("shop", "outdoor"): "Outdoor Gear Store",
        ("shop", "hunting"): "Hunting Supply Store",
        ("shop", "fishing"): "Fishing Supply Store",
        ("shop", "diving"): "Diving Equipment Store",
        ("shop", "cycling"): "Bicycle Shop",
        ("shop", "skate"): "Skate Shop",
        ("shop", "ski"): "Ski Shop",
        ("shop", "surf"): "Surf Shop",
        ("shop", "boat"): "Boat Dealer",
        ("shop", "trailer"): "Trailer Dealer",

        # --- Toys & Hobbies ---
        ("shop", "toys"): "Toy Store",
        ("shop", "model"): "Model Shop",
        ("shop", "hobby"): "Hobby Shop",
        ("shop", "games"): "Game Store",
        ("shop", "gift"): "Gift Shop",
        ("shop", "souvenirs"): "Souvenir Shop",
        ("shop", "lottery"): "Lottery Retailer",
        ("shop", "tobacco"): "Tobacco Shop",
        ("shop", "vape"): "Vape Shop",
        ("shop", "e-cigarette"): "Vape Shop",
        ("shop", "smoking"): "Smoking Accessories Store",

        # --- Industrial & Wholesale ---
        ("shop", "trade"): "Trade Supply Store",
        ("shop", "building_materials"): "Building Materials",
        ("shop", "agricultural"): "Agricultural Supply",
        ("shop", "construction"): "Construction Supply",
        ("shop", "plumbing"): "Plumbing Supply",
        ("shop", "electrical"): "Electrical Supply",
        ("shop", "tools"): "Tool Store",
        ("shop", "equipment_rental"): "Equipment Rental",
        ("shop", "industrial"): "Industrial Supply",
        ("shop", "warehouse"): "Warehouse Store",
        ("shop", "scrap_yard"): "Scrap Yard",
        ("shop", "recycling"): "Recycling Center",

        # --- Florists & Garden ---
        ("shop", "florist"): "Florist",
        ("shop", "plants"): "Plant Nursery",
        ("shop", "flowers"): "Flower Shop",

        # --- Food & Beverage (Additional) ---
        ("shop", "water"): "Water Store",
        ("shop", "ice"): "Ice Store",
        ("shop", "frozen_food"): "Frozen Food Store",
        ("shop", "organic"): "Organic Food Store",
        ("shop", "vegan"): "Vegan Food Store",
        ("shop", "pasta"): "Pasta Store",
        ("shop", "spices"): "Spice Store",
        ("shop", "olive_oil"): "Olive Oil Store",
        ("shop", "honey"): "Honey Store",
        ("shop", "nut"): "Nut Store",
        ("shop", "pastry"): "Pastry Shop",
        ("shop", "pie"): "Pie Shop",

        # --- Religious & Cultural ---
        ("amenity", "place_of_worship"): "Place of Worship",
        ("amenity", "monastery"): "Monastery",
        ("amenity", "mosque"): "Mosque",
        ("amenity", "church"): "Church",
        ("amenity", "temple"): "Temple",
        ("amenity", "synagogue"): "Synagogue",
        ("amenity", "shrine"): "Shrine",

        # --- Transportation ---
        ("amenity", "bus_station"): "Bus Station",
        ("amenity", "taxi"): "Taxi Stand",
        ("amenity", "parking"): "Parking Lot",
        ("amenity", "bicycle_parking"): "Bicycle Parking",
        ("amenity", "bicycle_rental"): "Bicycle Rental",
        ("amenity", "car_rental"): "Car Rental",
        ("amenity", "car_sharing"): "Car Sharing",
        ("amenity", "ferry_terminal"): "Ferry Terminal",
        ("amenity", "train_station"): "Train Station",
        ("amenity", "tram_station"): "Tram Station",
        ("amenity", "subway_entrance"): "Subway Entrance",
        ("amenity", "aerodrome"): "Airport",
        ("amenity", "airport"): "Airport",

        # --- Communication ---
        ("amenity", "internet_cafe"): "Internet Cafe",
        ("amenity", "coworking_space"): "Coworking Space",
        ("shop", "telecommunication"): "Telecom Store",

        # --- Miscellaneous Services ---
        ("amenity", "laundry"): "Laundry",
        ("amenity", "dry_cleaning"): "Dry Cleaner",
        ("amenity", "toilets"): "Public Restroom",
        ("amenity", "shower"): "Public Shower",
        ("amenity", "crematorium"): "Crematorium",
        ("amenity", "funeral_hall"): "Funeral Home",
        ("amenity", "grave_yard"): "Cemetery",
        ("amenity", "waste_basket"): "Trash Can",
        ("amenity", "waste_disposal"): "Waste Disposal",
        ("amenity", "recycling"): "Recycling Center",
        ("office", "funeral_director"): "Funeral Director",
        ("shop", "funeral_director"): "Funeral Director",
        ("shop", "photographer"): "Photography Studio",
        ("shop", "frame"): "Framing Shop",
        ("shop", "storage_rental"): "Storage Rental",
        ("shop", "radiotechnics"): "Radio Equipment Store",
        ("shop", "satellite"): "Satellite Equipment Store",
        ("shop", "solar_equipment"): "Solar Equipment Store",
        ("shop", "wind_equipment"): "Wind Equipment Store",
        ("shop", "energy_equipment"): "Energy Equipment Store",
    }

    @staticmethod
    def classify(
        tags: Dict,
        db: Optional[Session] = None
    ) -> str:
        """
        Classify OSM business tags.

        Priority:
        1. Database Mapping
        2. Default Mapping
        3. Other
        """

        if not tags:
            return "Other"

        classification = (
            BusinessClassifier
            ._from_database(tags, db)
        )

        if classification:
            return classification

        classification = (
            BusinessClassifier
            ._from_default_mapping(tags)
        )

        if classification:
            return classification

        return "Other"

    @staticmethod
    def _from_database(
        tags: Dict,
        db: Optional[Session]
    ) -> Optional[str]:

        if db is None:
            return None

        for key, value in tags.items():

            mapping = (
                db.query(ClassificationMapping)
                .filter(
                    ClassificationMapping.osm_key == key,
                    ClassificationMapping.osm_value == str(value),
                    ClassificationMapping.is_active == True
                )
                .first()
            )

            if mapping:
                return mapping.classification

        return None

    @staticmethod
    def _from_default_mapping(
        tags: Dict
    ) -> Optional[str]:

        for key, value in tags.items():

            classification = (
                BusinessClassifier
                .DEFAULT_MAPPING
                .get(
                    (key, str(value))
                )
            )

            if classification:
                return classification

        return None