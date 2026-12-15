# Class presentation content from the supplied project brief.

from random import Random

from data.profile_reviews import build_profile_reviews

BLOGS = [{'id': '1',
  'title': 'Seven Days in Hunza: What I Wish I Knew Before Going',
  'name': 'Areeba Malik',
  'country': 'Pakistan',
  'summary': 'Road conditions on the Karakoram Highway, the best months to visit, what to pack for '
             'cold nights, and why leaving one free day in the plan saved the whole trip.'},
 {'id': '2',
  'title': 'Samarkand on a Student Budget',
  'name': 'Hamza Tariq',
  'country': 'Uzbekistan',
  'summary': 'How three friends covered Samarkand and Bukhara with trains, family guesthouses and '
             'bazaar lunches, with a day-by-day cost breakdown.'},
 {'id': '3',
  'title': 'Istanbul for the First Time: Ferries, Simit and a Lost Charger',
  'name': 'Sana Qureshi',
  'country': 'Turkey',
  'summary': 'A relaxed four-day diary covering the Bosphorus ferry, the best breakfast streets and '
             'small mistakes to avoid on day one.'},
 {'id': '4',
  'title': 'Snorkeling in the Maldives Without Paying Resort Prices',
  'name': 'Zainab Ali',
  'country': 'Maldives',
  'summary': 'Staying on local islands, booking reef trips directly, and still seeing turtles and reef '
             'sharks for much less.'},
 {'id': '5',
  'title': 'Kyoto in Autumn: A Slow Itinerary',
  'name': 'Daniyal Shah',
  'country': 'Japan',
  'summary': 'Early shrine walks, quiet side streets and two sights a day across three Kyoto neighborhoods.'},
 {'id': '6',
  'title': 'Cairo for Beginners: Markets, Metro and Bargaining',
  'name': 'Maryam Iqbal',
  'country': 'Egypt',
  'summary': 'How to get around Cairo, compare prices in Khan el-Khalili and plan a separate morning at Giza.'}]

REVIEWS = build_profile_reviews([{'id': 'PK1',
  'name': 'Faizan Ahmed',
  'stars': 5,
  'text': 'Beautiful route and a very good guide. The Attabad Lake stop was the highlight for our '
          'group.'},
 {'id': 'UZ2',
  'name': 'Hira Nadeem',
  'stars': 5,
  'text': 'Smooth plan, comfortable hotels, and the Registan at sunset was unforgettable.'},
 {'id': 'TR2',
  'name': 'Omar Siddiqui',
  'stars': 4,
  'text': 'The balloon morning was magic. One day felt a little rushed, but great value overall.'},
 {'id': 'MV2',
  'name': 'Noor Fatima',
  'stars': 5,
  'text': 'Saw turtles on the very first snorkel. Staying on a local island kept the cost reasonable.'},
 {'id': 'JP2',
  'name': 'Ali Raza',
  'stars': 4,
  'text': 'Well planned temple days. Trains are fast, so there was plenty of room to rest.'},
 {'id': 'EG2',
  'name': 'Mehwish Khan',
  'stars': 4,
  'text': 'The Nile cruise was relaxing and the Luxor temples were incredible. The food could be '
          'better.'},
 {'id': 'CN1',
  'name': 'Talha Mahmood',
  'stars': 5,
  'text': 'The Great Wall day was timed perfectly to avoid crowds. Would book again.'},
 {'id': 'IR1',
  'name': 'Rabia Anwar',
  'stars': 4,
  'text': 'Isfahan’s squares and Persepolis were stunning, and the hospitality everywhere was warm.'},
 {'id': 'SA3',
  'name': 'Usman Javed',
  'stars': 5,
  'text': 'The rock tombs at sunset are worth the whole trip. Very well organised.'},
 {'id': 'MN3',
  'name': 'Sadia Hussain',
  'stars': 5,
  'text': 'Gobi dunes and starry nights. Tough but amazing, and the ger camps were cosy.'}])

COMMENTS = [{'id': '1',
  'name': 'Kamran Butt',
  'text': 'Thanks for the packing tips! Was the road to Passu open in October?'},
 {'id': '1',
  'name': 'Areeba Malik',
  'text': 'I’d confirm the road with a local driver for your dates. Keep an open day in case the route changes.'},
 {'id': '2',
  'name': 'Laiba Zafar',
  'text': 'Love the cost breakdown. Which guesthouse did you stay at in Bukhara?'},
 {'id': '2',
  'name': 'Hamza Tariq',
  'text': 'I’d start by comparing family guesthouses around Lyabi-Hauz. Check the total for your group and ask about station pickup.'},
 {'id': '3', 'name': 'Imran Yousaf', 'text': 'The lost charger story made me laugh. Great ferry tip!'},
 {'id': '4',
  'name': 'Ayesha Rehman',
  'text': 'Super helpful. Is June a good month to see the turtles?'},
 {'id': '5',
  'name': 'Waleed Sheikh',
  'text': 'Two sights a day is exactly the right idea. Saving this for my trip.'},
 {'id': '6',
  'name': 'Fatima Zahid',
  'text': 'The metro advice was perfect. It fixed my plan for the first day.'}]

for story_id, examples in {
    "1": (
        ("Maha Sheikh", "I’m putting Attabad and Passu on one day and keeping Karimabad on foot. That makes the driver quote much easier to compare."),
        ("Bilal Danish", "Good point about room heating. I’m adding that to my guesthouse questions along with late check-in."),
        ("Saira Mir", "Our group wants different amounts of walking. A long tea stop below Baltit gives us an easy place to regroup."),
        ("Zain Baig", "I’ve moved my lake booking to a flexible day so there’s room for a road delay."),
    ),
    "2": (
        ("Hassan Qureshi", "The room-share column solves the awkward part when two of us want a museum and one wants to walk instead."),
        ("Nimra Shah", "I had the train on the spreadsheet and missed taxis from both stations. Added a separate line for each ride."),
        ("Adeel Raja", "We’re doing the Registan and one long lunch on the first day. It leaves room to add another admission later."),
        ("Sana Rafiq", "Keeping shopping separate from group expenses should save us a lot of time when we split the bill."),
    ),
    "3": (
        ("Hafsa Javed", "I wrote down both ferry piers and a backup return service. It makes the breakfast trip feel easier to plan."),
        ("Kamran Mir", "I’m starting in Galata and ending by the water so our uphill section is optional."),
        ("Zoya Sarwar", "Saving the hotel address as the host writes it is a great detail. I’ll do the same for the ferry stop."),
        ("Faheem Khan", "We picked one Sultanahmet interior and kept the rest of the morning for the square. The day already feels less rushed."),
        ("Meera Iqbal", "The idea of using the last day for a favorite neighborhood suits our group better than booking another tour."),
    ),
    "4": (
        ("Sameer Abbas", "My room quote looked cheap until I added the two island transfers. The article helped me compare the full stay."),
        ("Iqra Mahmood", "I’m asking for the reef trip’s cancellation policy in writing before we pick an outing."),
        ("Noor Raza", "One of us is a first-time snorkeler. I’ve added equipment fit and a suitable entry point to the questions for the operator."),
        ("Nida Akram", "The village lunch and walk are now our rough-sea backup. I like having something ready for that day."),
        ("Uzair Ahmed", "I hadn’t factored in the pier-to-airport ride on the final day. We’ll keep that morning free."),
        ("Sana Malik", "I’m asking the guesthouse which dock to use before choosing between the public boat and a speedboat."),
        ("Adil Khan", "We’ll keep one afternoon free so we can move the snorkel trip if the sea is rough."),
    ),
    "5": (
        ("Farah Tufail", "Putting Arashiyama and its riverside walk on the same day saved us a cross-city lunch transfer."),
        ("Imran Sheikh", "A turnaround point at Fushimi Inari will be helpful for our friends who want a shorter walk."),
        ("Amna Zafar", "I’m allowing an extra block for the slopes and side streets around Kiyomizu instead of adding another temple."),
        ("Taha Mahmood", "The rain version helped me choose which activities to reserve first and which ones to keep open."),
        ("Rida Saleem", "We’ll leave the final afternoon free in case the garden we picked works better on a different day."),
        ("Dania Ahmed", "I’m noting the entrance and nearest bus stop for each temple so we can choose a shorter route in the rain."),
        ("Kiran Shah", "A separate morning for Nara gives us time to see the park without rushing back to Kyoto."),
        ("Nadia Rauf", "We’ll pick a meeting point near the station in case some of us want to finish the hill walk earlier."),
    ),
    "6": (
        ("Sara Nawaz", "Giving the market its own meal break takes the pressure off choosing a souvenir in the first shop."),
        ("Asad Malik", "I made separate budget lines for the plateau and an optional interior visit. It’s clearer for everyone in our group."),
        ("Mahnoor Bukhari", "Writing the hotel landmark beside the address will help us when we come back after the market."),
        ("Omar Rafi", "We’re keeping the Giza morning separate from the Cairo market and leaving the afternoon open for the return."),
        ("Hiba Tariq", "Checking what the stated price includes is the first bargaining tip I’ll put in my notes."),
    ),
}.items():
    rng = Random(f"blog:{story_id}")
    supplied = sum(comment["id"] == story_id for comment in COMMENTS)
    additional = rng.randint(2, 10) - supplied
    COMMENTS.extend({"id": story_id, "name": name, "text": text} for name, text in rng.sample(examples, additional))

COMMENTS = [dict(comment, from_profile=True) for comment in COMMENTS]
