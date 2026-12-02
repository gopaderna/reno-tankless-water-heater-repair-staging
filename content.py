"""All site copy lives here. Edit text, services and cities in this file, then run build.py."""

BRAND = "Reno Tankless Water Heater Repair"
PHONE = "555-555-555"          # placeholder - swap for the tracking number when the site is rented
PHONE_TEL = "555555555"
EMAIL = "info@example.com"      # placeholder
# Quote forms are sent by FormSubmit (formsubmit.co) to this address.
# After the first test submission, FormSubmit emails an activation link plus a random alias -
# paste that alias here to hide the real email from page source.
FORM_EMAIL = "gopaderna@gmail.com"
HOURS = "Mon–Sat 7:00am–7:00pm"
HOURS_SCHEMA = ["Mo-Sa 07:00-19:00"]
CITY, STATE, ZIP = "Reno", "NV", "89501"
CITY_ZIPS = "89501–89523"
GEO = (39.5296, -119.8138)
BIZ_TYPE = "Plumber"

# Pexels photo IDs (free to use, hotlinked from images.pexels.com)
IMG = {
    "hero": (6419128, "Plumber's hands fitting steel water pipes"),
    "pipes": (16509869, "Technician tightening a pipe fitting with a spanner"),
    "fitting": (29226620, "Plumber installing a pipe connection with professional tools"),
    "gauge": (7937300, "Pressure gauge on steel water pipes"),
    "shower": (8142977, "Modern bathroom with a glass shower enclosure"),
    "bath2": (7031865, "Bright bathroom with a glass shower and modern fixtures"),
    "bath3": (3741317, "Light bathroom with a built-in shower cabin"),
    "showerhead": (1909656, "Stainless steel shower head in a bathroom"),
    "tools": (8985910, "Technician organizing a professional tool set"),
}

SERVICES = [
    {
        "slug": "tankless-water-heater-repair",
        "name": "Tankless Water Heater Repair",
        "short": "Fast diagnosis and repair for gas and electric tankless units.",
        "kw": "tankless water heater repair in Reno, NV",
        "title": "Tankless Water Heater Repair Reno NV | Same-Day Service",
        "meta": "No hot water? We repair Rinnai, Navien, Noritz, Rheem, Takagi and other tankless water heaters in Reno, NV. Call 555-555-555 for fast service.",
        "img": "fitting",
        "intro": [
            "When a tankless water heater quits, the whole house feels it: cold showers, a dishwasher that won't clean and a family that's not happy. We repair gas and electric tankless units throughout Reno, and we come ready with the tools and common parts to fix most problems in one visit.",
            "We work on the major brands, including Rinnai, Navien, Noritz, Rheem, Takagi, Bosch and A.O. Smith. Every repair starts with a real diagnosis: we read the error history, check gas pressure, venting, flow sensors and the heat exchanger, then explain what's wrong and what it will cost before we start.",
        ],
        "signs": ["No hot water at all", "Water goes hot, then cold (the 'cold water sandwich')", "Error code on the controller", "Unit won't ignite or keeps shutting off", "Low hot water flow or pressure", "Strange noises, leaks or a burning smell"],
        "includes": ["Error code and fault history check", "Ignition, flame rod and igniter testing", "Flow sensor and inlet filter service", "Gas pressure and venting inspection", "Replacement of failed parts", "Full operation test before we leave"],
        "faqs": [
            ("Do you repair all tankless brands?", "We service most major brands, including Rinnai, Navien, Noritz, Rheem, Takagi, Bosch and A.O. Smith. Tell us your model when you call."),
            ("Is it worth repairing an older tankless unit?", "Often, yes. Well-maintained tankless heaters commonly last 15–20 years. We'll give you an honest repair-versus-replace recommendation."),
            ("Can you come the same day?", "Same-day service depends on the schedule. Call 555-555-555 and we'll give you the earliest available time."),
        ],
    },
    {
        "slug": "tankless-water-heater-installation",
        "name": "Tankless Water Heater Installation",
        "short": "Properly sized, vented and set up for Reno's altitude.",
        "kw": "tankless water heater installation in Reno, NV",
        "title": "Tankless Water Heater Installation Reno NV | Expert Installers",
        "meta": "Professional tankless water heater installation in Reno, NV. Correct sizing, gas line, venting and high-altitude setup. Call 555-555-555 for a free quote.",
        "img": "pipes",
        "intro": [
            "A tankless water heater is only as good as its installation. Undersized gas lines, poor venting and units that aren't set up for altitude are the most common reasons we see tankless heaters struggle around Reno.",
            "Reno sits at roughly 4,500 feet, and many gas tankless units need high-altitude settings to burn correctly. We size the unit to your household's real hot water demand, check that your gas supply can feed it, and set it up to the manufacturer's instructions so you get the performance you paid for.",
        ],
        "signs": ["Your tank water heater is 10+ years old", "You keep running out of hot water", "You want to free up garage or closet space", "Your energy bills are climbing", "You're remodeling or adding a bathroom", "Your current tankless unit is undersized"],
        "includes": ["Hot water demand and sizing review", "Gas line capacity check and upgrades", "Venting and condensate drain installation", "High-altitude configuration", "Isolation valves for easy future flushing", "Haul-away of the old water heater"],
        "faqs": [
            ("How big a tankless unit do I need?", "It depends on how many fixtures run at once and the incoming water temperature, which is cold in Reno winters. We size it based on your home, not a guess."),
            ("Will my gas line work for tankless?", "Many homes need a larger gas line because tankless burners draw a lot of gas when running. We check this before quoting."),
            ("How long does installation take?", "A straightforward replacement usually takes most of a day. Tank-to-tankless conversions can take longer."),
        ],
    },
    {
        "slug": "tankless-descaling-flushing",
        "name": "Tankless Descaling & Flushing",
        "short": "Remove mineral scale to restore performance and protect the heat exchanger.",
        "kw": "tankless water heater descaling and flushing in Reno, NV",
        "title": "Tankless Water Heater Flush & Descaling Reno NV",
        "meta": "Mineral buildup is the #1 enemy of tankless water heaters. We flush and descale tankless units in Reno, NV to restore hot water and extend unit life. Call 555-555-555.",
        "img": "gauge",
        "intro": [
            "Minerals in the water slowly coat the inside of a tankless heat exchanger. Scale makes the unit work harder, triggers error codes, reduces hot water flow and can eventually damage the heat exchanger itself.",
            "Most manufacturers recommend flushing a tankless water heater at least once a year, and more often in areas with harder water. We circulate a descaling solution through the unit, clean the inlet filter, check for scale-related error codes and make sure everything is running at full efficiency.",
        ],
        "signs": ["It's been a year or more since the last flush", "Scale or limescale error codes", "Water temperature fluctuates", "Reduced hot water flow", "Unit is louder than usual", "White crust on faucets and shower heads"],
        "includes": ["Descaling solution flush of the heat exchanger", "Inlet water filter cleaning", "Isolation valve check (or installation)", "Error history review", "Combustion and venting check", "Water softener and scale-prevention advice"],
        "faqs": [
            ("How often should a tankless water heater be flushed?", "At least once a year for most homes. Homes with harder water or heavy use may need it every six months."),
            ("Can I flush it myself?", "Some homeowners do, if the unit has service valves. A professional flush also includes a full inspection that catches problems early."),
            ("Does flushing void my warranty?", "No. Skipping maintenance is what can affect warranty coverage for scale damage. Check your manufacturer's terms."),
        ],
    },
    {
        "slug": "tankless-error-code-troubleshooting",
        "name": "Error Code Troubleshooting",
        "short": "We decode the error and fix the cause, not just reset the unit.",
        "kw": "tankless water heater error code troubleshooting in Reno, NV",
        "title": "Tankless Water Heater Error Codes Reno NV | Troubleshooting",
        "meta": "Rinnai, Navien or Noritz showing an error code? Our Reno technicians diagnose and fix the cause of tankless error codes. Call 555-555-555.",
        "img": "tools",
        "intro": [
            "Tankless water heaters report problems through error codes, but the code only points to where to look. An ignition failure code, for example, can come from gas supply, a dirty flame rod, venting or a failing igniter.",
            "Resetting the unit might bring the hot water back for a day, but the code usually returns. We trace the code to the real cause, fix it, and show you what we found.",
        ],
        "signs": ["Ignition failure codes", "Flame loss or flame failure codes", "Overheat or scale buildup codes", "Venting or exhaust codes", "Flow sensor or water flow codes", "Code returns after resetting"],
        "includes": ["Error code lookup for your specific model", "Gas supply and pressure test", "Flame rod and igniter inspection", "Venting and air intake inspection", "Sensor and thermistor testing", "Repair and re-test"],
        "faqs": [
            ("Can I just reset the unit?", "You can try once by turning it off and on. If the code comes back, there's an underlying problem that needs attention."),
            ("Do error codes mean the same thing on every brand?", "No. Each manufacturer uses its own codes, so we look them up for your exact model."),
            ("What does it mean if my unit shows a code in winter only?", "Cold-weather codes can relate to freezing, venting or gas pressure drops. These are common in Reno winters."),
        ],
    },
    {
        "slug": "tank-to-tankless-conversion",
        "name": "Tank-to-Tankless Conversion",
        "short": "Upgrade from a bulky tank to endless hot water.",
        "kw": "tank to tankless water heater conversion in Reno, NV",
        "title": "Tank to Tankless Conversion Reno NV | Upgrade Your Water Heater",
        "meta": "Switch from a tank water heater to tankless in Reno, NV. We handle sizing, gas line, venting and permits. Call 555-555-555 for a free quote.",
        "img": "bath2",
        "intro": [
            "Going tankless means no more waiting for a tank to reheat and more space in your garage or utility closet. It also means you only heat water when you use it.",
            "A conversion is more involved than swapping a tank, because tankless units usually need a different gas line size, new venting and a dedicated electrical outlet. We plan the whole job up front so there are no surprises.",
        ],
        "signs": ["Your tank is near the end of its life", "Your family runs out of hot water", "You want more garage or closet space", "You want lower standby energy loss", "You're planning to stay in the home long-term", "Your tank is leaking or rusting"],
        "includes": ["Home assessment and unit sizing", "Removal and disposal of the old tank", "Gas line upsizing when needed", "New venting and condensate drain", "Electrical outlet for the unit when needed", "Permit coordination where required"],
        "faqs": [
            ("Is tankless worth it in Reno?", "For many households, yes, especially larger families who run out of hot water. We'll go over the costs and savings honestly."),
            ("Will I get hot water instantly?", "Tankless heaters provide endless hot water, but not instant hot water at the tap. A recirculation system can shorten the wait."),
            ("Do I need a permit?", "Water heater replacements and gas work often require a permit. We'll tell you what applies to your project."),
        ],
    },
    {
        "slug": "gas-line-venting-service",
        "name": "Gas Line & Venting Service",
        "short": "Correct gas supply and safe venting for tankless performance.",
        "kw": "tankless gas line and venting service in Reno, NV",
        "title": "Tankless Gas Line & Venting Repair Reno NV",
        "meta": "Undersized gas lines and bad venting cause most tankless problems. We inspect, repair and upgrade gas lines and venting in Reno, NV. Call 555-555-555.",
        "img": "pipes",
        "intro": [
            "Gas tankless water heaters fire large burners in short bursts, so they need a gas supply sized to match. An undersized line can cause ignition failures, temperature swings and error codes, especially when other gas appliances are running.",
            "Venting matters just as much. Blocked, damaged or incorrect venting is a safety issue. We inspect the whole path from the gas meter to the vent termination.",
        ],
        "signs": ["Problems when the furnace or stove is also running", "Ignition or flame failure codes", "Water temperature drops at high demand", "Damaged, disconnected or sagging vent pipe", "Condensation dripping from the vent", "Ice buildup at the vent termination in winter"],
        "includes": ["Gas pressure test under load", "Gas line sizing review", "Gas line upgrades and repairs", "Vent pipe inspection and repair", "Condensate drain and neutralizer check", "Combustion air and clearances check"],
        "faqs": [
            ("How do I know if my gas line is too small?", "Common signs are ignition codes and temperature drops when several fixtures or gas appliances run at once. A pressure test under load confirms it."),
            ("Why does my vent drip water?", "Condensing tankless units produce condensate. A drip can be normal, or it can mean the drain or venting slope needs correction."),
            ("What should I do if I smell gas?", "Leave the house immediately and call your gas utility or 911 from outside. Don't use switches or flames."),
        ],
    },
    {
        "slug": "freeze-protection-winterization",
        "name": "Freeze Protection & Winter Service",
        "short": "Protect your tankless unit from Reno's freezing nights.",
        "kw": "tankless water heater freeze protection in Reno, NV",
        "title": "Tankless Water Heater Freeze Repair & Winterization Reno NV",
        "meta": "Reno winters can freeze and crack tankless water heaters. We repair freeze damage and set up freeze protection in Reno, NV. Call 555-555-555.",
        "img": "showerhead",
        "intro": [
            "Reno regularly sees freezing nights in winter, and a tankless water heater in a garage, crawlspace or exterior wall is exposed to that cold. Most units have built-in freeze protection, but it only works when the unit has power and gas, and it doesn't protect the exposed piping.",
            "We repair freeze-damaged units and piping, and we help prevent the next freeze with pipe insulation, drain-down procedures for vacation homes and checks of the unit's freeze-protection system.",
        ],
        "signs": ["No hot water after a cold night", "Water leaking from the unit after a freeze", "Freeze-related error codes", "Exposed water lines near the unit", "Vacation or second home left empty in winter", "Unit installed on an exterior wall"],
        "includes": ["Freeze damage inspection", "Heat exchanger and piping leak repair", "Pipe insulation for exposed lines", "Freeze-protection system check", "Drain-down for vacant homes", "Winter readiness tips"],
        "faqs": [
            ("Can a tankless water heater freeze?", "Yes. If power or gas is lost, or exposed pipes aren't protected, water inside the unit or piping can freeze and crack components."),
            ("Should I unplug my tankless heater in winter?", "No. The built-in freeze protection needs power. Leaving it unplugged is one of the most common causes of freeze damage."),
            ("What about my cabin or vacation home?", "If a home will be empty and unheated, the safest option is draining the unit. We can do this for you."),
        ],
    },
    {
        "slug": "tankless-maintenance-plans",
        "name": "Annual Tankless Maintenance",
        "short": "Yearly service that keeps your unit efficient and under warranty.",
        "kw": "tankless water heater maintenance in Reno, NV",
        "title": "Tankless Water Heater Maintenance Reno NV | Annual Service",
        "meta": "Annual tankless water heater maintenance in Reno, NV: flush, filter cleaning, combustion and venting check. Keep your unit running for years. Call 555-555-555.",
        "img": "bath3",
        "intro": [
            "A tankless water heater can last much longer than a tank, but only with regular maintenance. A yearly visit catches small problems before they turn into a cold shower and a big repair bill.",
            "Our annual service combines a descaling flush with a full inspection of the burner, venting, sensors and connections, so your unit runs efficiently all year.",
        ],
        "signs": ["You've never had the unit serviced", "It's been more than a year since the last service", "You want to protect your warranty", "Your home has hard water", "You've moved into a home with an existing tankless unit", "You want to avoid surprise breakdowns"],
        "includes": ["Descaling flush", "Inlet filter cleaning", "Burner and flame inspection", "Venting and condensate check", "Temperature and flow test", "Written service notes for your records"],
        "faqs": [
            ("Why does maintenance matter for warranty?", "Many manufacturers require proper installation and maintenance, and scale damage from skipped maintenance may not be covered."),
            ("How long does a maintenance visit take?", "Usually around an hour to an hour and a half."),
            ("Can you send a reminder each year?", "Yes. Ask us when you book and we'll note it on your service record."),
        ],
    },
]

CITIES = [
    {
        "slug": "sparks-nv", "name": "Sparks", "zips": "89431, 89434, 89436", "dir": "right next door, east of central Reno",
        "roads": "I-80, Pyramid Way, McCarran Blvd and Vista Blvd",
        "spots": "Victorian Square, the Sparks Marina and Wingfield Springs",
        "img": "bath2",
        "local": "Sparks has a big mix of newer subdivisions with tankless units already installed and older homes ready to upgrade. Many newer Sparks homes have units that have never been flushed, which is one of the most common causes of the error codes we fix there.",
    },
    {
        "slug": "south-reno-nv", "name": "South Reno", "zips": "89511, 89521", "dir": "on the south side of the city toward Mt. Rose",
        "roads": "I-580, the Mt. Rose Highway, Veterans Pkwy and S. Virginia St",
        "spots": "Damonte Ranch, the Galena area and The Summit shopping center",
        "img": "shower",
        "local": "South Reno homes are larger on average, and many run high-capacity or multiple tankless units with recirculation. Homes higher up toward Galena see colder winter nights, so freeze protection and correct high-altitude setup matter even more.",
    },
    {
        "slug": "spanish-springs-nv", "name": "Spanish Springs", "zips": "89436, 89441", "dir": "north of Sparks along Pyramid Way",
        "roads": "Pyramid Way, La Posada Dr and Eagle Canyon Dr",
        "spots": "the Pyramid Way corridor and Spanish Springs' newer neighborhoods",
        "img": "bath3",
        "local": "Spanish Springs is full of newer family homes where the tankless water heater gets a workout every morning. We help with sizing upgrades, recirculation setups and annual maintenance so busy households don't run short.",
    },
    {
        "slug": "sun-valley-nv", "name": "Sun Valley", "zips": "89433", "dir": "just north of Reno",
        "roads": "Sun Valley Blvd, US-395 and El Rancho Dr",
        "spots": "Sun Valley Regional Park and the neighborhoods along Sun Valley Blvd",
        "img": "fitting",
        "local": "Many Sun Valley homeowners are converting from older tank water heaters to tankless. We plan conversions carefully, checking gas supply and venting first, so the new unit performs the way it should.",
    },
    {
        "slug": "verdi-nv", "name": "Verdi", "zips": "89439", "dir": "west of Reno along the Truckee River near the California line",
        "roads": "I-80 and Old Highway 40",
        "spots": "the Truckee River corridor and Verdi's foothill properties",
        "img": "showerhead",
        "local": "Verdi's higher elevation and colder nights make freeze protection a priority. We also see a lot of well water in the area, which can carry extra minerals, so regular descaling is important for tankless units here.",
    },
    {
        "slug": "cold-springs-nv", "name": "Cold Springs", "zips": "89508", "dir": "northwest of Reno off US-395",
        "roads": "US-395, White Lake Pkwy and Village Pkwy",
        "spots": "Cold Springs Valley and the neighborhoods around White Lake",
        "img": "gauge",
        "local": "As the name suggests, Cold Springs gets cold. Garage-installed tankless units and exposed piping are at risk during hard freezes, so we focus on winter readiness along with everyday repairs.",
    },
    {
        "slug": "lemmon-valley-nv", "name": "Lemmon Valley", "zips": "89506", "dir": "north of Reno off US-395",
        "roads": "US-395, Lemmon Dr and Military Rd",
        "spots": "Swan Lake and the Lemmon Valley neighborhoods",
        "img": "pipes",
        "local": "Lemmon Valley homeowners call us for everything from no-hot-water emergencies to planned tank-to-tankless upgrades. We know the area's housing and plan our visits to get you hot water quickly.",
    },
    {
        "slug": "carson-city-nv", "name": "Carson City", "zips": "89701, 89703, 89705, 89706", "dir": "about 30 miles south of Reno via I-580",
        "roads": "I-580, US-50 and Carson Street",
        "spots": "the Nevada State Capitol area and Carson City's west-side neighborhoods",
        "img": "bath2",
        "local": "We travel down I-580 to serve Carson City homeowners with tankless repair, installation and maintenance. Call ahead and we'll schedule a visit that fits your day.",
    },
]
