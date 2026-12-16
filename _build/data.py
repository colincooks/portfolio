"""All site content. Edit this file, then run: python3 _build/build.py"""

WIX = "https://static.wixstatic.com/media/{0}/v1/fit/w_1600,h_1600,q_85/{0}"
WIXV = "https://video.wixstatic.com/video/{0}/720p/mp4/file.mp4"

SITE = {
    "name": "Colin O'Byrne",
    "full_name": "Brandon Colin O'Byrne",
    "tagline": "Mechanical Engineering · Boston University",
    "email": "colin.obyrne77@gmail.com",
    "phone": "(925) 330-8207",
    "phone_href": "+19253308207",
    "linkedin": "",  # paste your LinkedIn URL here to show it
    "resume": "https://www.bcobyrne.com/_files/ugd/a7bc8e_2f6b43db9f7b4c33862fad88e39bcd86.pdf",
    "domain": "www.bcobyrne.com",
}

INTRO = ("I’m a senior Mechanical Engineering student at Boston University with a strong focus on "
         "mechanical design and manufacturing. Welcome to my portfolio of hands-on projects rooted in "
         "real-world engineering, production, and creativity!")

ABOUT = [
    "I fell in love with building through my first lego set, design during my first time in an innovation "
    "studio, and manufacturing throughout my first shop class.",
    "Now as a university student I do everything in my power to spend time in the design & manufacturing "
    "space. I work in BU's Engineering Product Innovation Center (EPIC), am a member of Terrier Motorsport "
    "(Formula SAE Electric), and spend a majority of my free time designing and building personal projects.",
]

EXPERIENCE = [
    {"role": "Mechanical Engineering Intern", "org": "Acushnet Company (Titleist)", "when": "Summer 2026",
     "text": "I worked on the Aerodynamics team within Golf Ball R&D, where I invented a new testing process "
             "using resin printing and post-processing. I ran a DOE across material, support profile, and "
             "processing method, built a MATLAB script to quantify results, and filed a U.S. provisional "
             "patent on the process."},
    {"role": "Mechanical Engineering Intern", "org": "Acushnet Company (Titleist)", "when": "Summer 2025",
     "text": "I worked at the Engineering & Technology Center (ETC), designing and prototyping custom fixtures "
             "and tooling for high-volume operations, including one that cut cycle time 20%. I also identified "
             "parts to convert from machining to 3D printing, cutting lead time from 6 weeks to 1 day and "
             "saving $50 per part."},
    {"role": "Lab Assistant", "org": "BU Engineering Product Innovation Center (EPIC)", "when": "May 2024 – Present",
     "text": "I train and support 150+ users each semester through the concept-to-prototype process, and I own "
             "EPIC's continuous improvement program, running root-cause analyses and implementing process "
             "changes across our 15,000 sq ft facility. I also maintain our HAAS CNC mill."},
]

EDUCATION = [
    ("Boston University", "B.S. Mechanical Engineering", "September 2023 – Present"),
    ("The Athenian School", "High School", "Graduated May 2023"),
    ("Singapore American School (SAS)", "Middle School", ""),
    ("International School of Basel (ISB)", "Elementary School", ""),
]

PHOTOS_WORK = ["photos/photos-img-0161.jpg", "photos/photos-img-2950.jpg", "photos/photos-dsc5439.jpg"]
PHOTOS_OUTSIDE = ["photos/photos-1t9a8894.jpg", "photos/photos-dsc-0261.jpg", "photos/photos-img-0227.jpg"]
HEADSHOT = "photos/photos-o-byrne-brandon-515-1107-retouched.jpg"
EDU_PHOTO = "photos/photos-240afeda-68e7-4f53-99b9-4e45037fc76c.jpg"

CATEGORIES = [
    ("personal-projects", "Personal Projects", "Things I design and machine on my own time."),
    ("epic-projects", "EPIC Projects", "Improvements I've designed and built for BU's Engineering Product Innovation Center."),
    ("university-projects", "University Projects", "Coursework projects at Boston University."),
    ("high-school-projects", "High School Projects", "Where it started: projects from The Athenian School."),
]

# media: "folder/file.jpg" = local image, ("video", "name") = local video, ("wix", id) = still on Wix,
# ("wixvideo", id, poster_id) = video still on Wix
P = []
def proj(cat, slug, title, year, text, media):
    P.append({"cat": cat, "slug": slug, "title": title, "year": year, "text": text, "media": media})

proj("personal-projects", "custom-putter", "Custom Putter", "Ongoing", [
    "As someone who loves golf and machining, there was a gigantic attraction to building my own putter head. This is an ongoing project that I have been working on, taking my time with each step in the process.",
    "I started with research on different aspects of a putter: toe flow, offset, neck, loft, lie. After deciding on starting points, I got into the CAD and 3D printing for different variations, finalized a first prototype. From there I worked on dialing in the CAM for the first prototype, taking me 3 versions to get it to where I wanted. Some of the changes I made were optimizing machining time, eliminating machining lines, and experimenting with step down and tool type for the back side slope.",
    "Now I am working on different face designs, chopping the base with a band saw and using custom fly cutter setups on an angled vice. You can see my first iteration below.",
    "I can't wait to weld on the hosel and test out my self made putter once the snow melts!",
], ["custom-putter/putt-a3-img-0764.jpg", "custom-putter/putt-a1-putta1cad.jpg", "custom-putter/putt-a1-putta1smallcadfront.jpg",
    "custom-putter/putt-a1-putta1smallcadback.jpg", "custom-putter/putt-a1-img-0755.jpg", "custom-putter/putt-a1-img-0759.jpg",
    "custom-putter/putt-a1-putterv1cam.jpg", "custom-putter/putt-a1-img-4313.jpg", "custom-putter/putt-a1-img-0374.jpg",
    "custom-putter/putt-a1-img-0757.jpg", "custom-putter/putt-a1-img-0758.jpg",
    "custom-putter/putt-a2-putterv2cam.jpg", "custom-putter/putt-a2-img-0416.jpg", "custom-putter/putt-a2-img-0417.jpg",
    "custom-putter/putt-a2-img-0760.jpg", "custom-putter/putt-a2-img-0761.jpg",
    "custom-putter/putt-a3-putterv3cam.jpg", "custom-putter/putt-a3-img-0475.jpg", "custom-putter/putt-a3-img-0476.jpg",
    "custom-putter/putt-a3-img-0477.jpg", "custom-putter/putt-a3-img-0763.jpg",
    "custom-putter/putt-facing-setups-img-0778.jpg", "custom-putter/putt-facing-setups-img-0781.jpg",
    ("video", "putter-surfacing-1"), ("video", "putter-surfacing-2"),
    "custom-putter/putt-surface-img-0408.jpg", "custom-putter/putt-surface-img-0418.jpg", "custom-putter/putt-surface-img-0419.jpg",
    "custom-putter/putt-surface-img-0422.jpg", "custom-putter/putt-surface-img-0762.jpg",
    "custom-putter/putt-face-img-0791.jpg", "custom-putter/putt-face-img-0795.jpg"])

proj("personal-projects", "chess-pawn", "Chess Pawn", "2024", [
    "As an attempt to become more familiar with the CNC ProtoTRAK Lathe's in our lab, I built a pawn for a chess set. This required multiple attempts to get the surface finish I was hoping for and it turned out great!",
], ["chess-pawn/pawn-img-0747.jpg", "chess-pawn/pawn-img-0748.jpg", "chess-pawn/pawn-img-0741.jpg", "chess-pawn/pawn-img-0742.jpg"])

proj("personal-projects", "coaster-project", "Coaster Project", "2024", [
    "For my first project on a CNC mill, I made a multi-layered coaster from HDPE on our HAAS CM-1. This involved CAD, CAM, and CNC operation!",
], ["coaster/coaster-img-0733.jpg", "coaster/coaster-coastercad.jpg", "coaster/coaster-coastercam.jpg",
    "coaster/coaster-img-0749.jpg", "coaster/coaster-img-0750.jpg"])

proj("personal-projects", "stainless-business-cards", "Stainless Business Cards", "2024", [
    "As an attempt to stand out at career fairs, I made stainless steel business cards to hand out. I used a surface grinder on both sides and then used CerMark Laser Marking Aerosol and our laser cutter to mark the steel.",
], ["business-cards/buis-card-img-0014.jpg", "business-cards/buis-card-buiscardcolinboth.jpg",
    "business-cards/buis-card-img-0734.jpg", "business-cards/buis-card-img-0773.jpg", ("video", "business-card")])

proj("personal-projects", "world-cup", "World Cup", "2024", [
    "Using a rotary roller attachment on a laser cutter, I engraved a glass with the flags of the 4 countries I have lived in. A fun challenge in this project was mapping the flags in CorelDRAW so they would be straight on the shrinking cylinder.",
], ["world-cup/glass-img-0728.jpg", "world-cup/glass-glassflagstraight.jpg", "world-cup/glass-glassflagangled.jpg", ("video", "glass")])

proj("epic-projects", "manual-mill-tool-chest", "Manual Mill Tool Chest", "2024", [
    "I was tasked with creating a tool chest system for the manual mills in EPIC that would standardize the organization and access to the different tooling. I designed initial prototypes and had design reviews with my managers, finalizing and implementing the design here on all our manual mills. I used a laser cutter to create the system.",
], ["tool-chest/tool-box-img-0743.jpg", "tool-chest/tool-box-toolsorttop.jpg", "tool-chest/tool-box-hammercorell.jpg"])

proj("epic-projects", "cnc-mill-maintenance", "CNC Mill Maintenance", "2025", [
    "As a second year lab assistant I got selected to do upkeep and maintenance on one of our HAAS CNC Mills. This includes keeping the coolant levels & concentration correct, the gridded fixture plate healthy, the tool box for the mill organized and complete, all the tool holders and bits operational, and general cleanliness of the space.",
], ["cnc-mill/haas-img-0767.jpg", "cnc-mill/haas-img-0766-2.jpg", "cnc-mill/haas-img-0768.jpg"])

proj("epic-projects", "cold-saw-maintenance", "Cold Saw Maintenance", "2024", [
    "For my first year as a lab assistant, I was assigned to do upkeep and maintenance on our cold saw. This included maintenance of the coolant level & concentration, saw blades, and the coolant pump system.",
], ["cold-saw/cold-saw-img-0738.jpg"])

proj("epic-projects", "blow-gun-hooks", "Blow Gun Hooks", "2025", [
    "After training someone on a manual mill during work, I realized that I needed to solve the problem of hooking our blow guns on the edge of the worktable. To solve this I designed, reviewed with my manager, and implemented these hooks on every manual mill in our lab. I used a water jet to cut the material and deburred all the pieces to ensure safety for the users in our space.",
], ["blow-gun-hooks/air-holder-img-0004.jpg", "blow-gun-hooks/air-holder-cad-photo.jpg", "blow-gun-hooks/air-holder-protolayout.jpg",
    "blow-gun-hooks/air-holder-protomake.jpg", "blow-gun-hooks/air-holder-img-0732.jpg", "blow-gun-hooks/air-holder-img-0003.jpg"])

proj("epic-projects", "wire-edm-manual", "Wire EDM Manual", "Ongoing", [
    "The most expensive machine we have at EPIC is the least used. This is because a wire EDM is more intimidating than a lot of our other machines, and it is not commonly used in school projects. I took on a project at work to try and make it less intimidating by creating a manual for making a circular cut and line cut. This project is still in progress but you can see the first draft of the manual below... more coming soon!",
], ["wire-edm/wire-img-0739.jpg", "wire-edm/wire-img-0740.jpg", "wire-edm/wire-wire-edm-manual.jpg"])

proj("epic-projects", "vinyl-numbering-on-haass", "Vinyl Numbering on HAAS's", "2024", [
    "We have 5 HAAS CNC Mills in our lab. To help distinguish them, I was tasked with using our vinyl cutter to number them.",
], ["vinyl/vinyl-img-0737.jpg", "vinyl/vinyl-img-0735.jpg", "vinyl/vinyl-img-0736.jpg"])

proj("university-projects", "tic-tac-toe-35-dof", "Tic-Tac-Toe (3.5 DOF)", "2026", [
    "For our final project in Electromechanical Design, we were tasked with creating a 3.5 degree of freedom system and chose to create a tic-tac-toe game.",
    "We started by designing, building, and iterating our first linear slide to make sure that we had a good starting point. Then while designing and building the remaining x and y linear slides we also planned out our board. From there we laser cut the game board out of 1/8th and 1/4th MDF, attaching it all with wood glue. Then we used the water jet and surface grinded the game pieces from 1018 steel. We chose these materials because MDF was supplied to us, and there was 1018 scrap in the machine shop we could use with our magnet. All of the brackets and the rack and pinion system were all designed in SolidWorks and 3D printed at EPIC (our machine shop).",
    "We used Arduino IDE with a MKS Base 1.0 board and an electromagnet as an end effector to pick up, hold, and then drop the game pieces.",
], [("wix", "a7bc8e_12edf003a2e14b198909376de4086dc1~mv2.jpeg"), ("wix", "a7bc8e_b2e212e5dadc45e1907e6803f68a0de0~mv2.jpeg"),
    ("wixvideo", "a7bc8e_3062f6aaeb744a87a9516daa25105e73", "a7bc8e_3062f6aaeb744a87a9516daa25105e73f000.jpg"),
    ("wixvideo", "a7bc8e_f98e5ead7cbd4adc9715ec3f098d90af", "a7bc8e_f98e5ead7cbd4adc9715ec3f098d90aff000.jpg")])

proj("university-projects", "jerk-control-cart", "Motor Speed Control Cart", "2026", [
    "For our first group project in Electromechanical Design, we designed and built a motorized cart capable of balancing a vertical bar while accelerating. The project had two phases: a SolidWorks Motion Analysis simulation to determine system constraints, followed by physical fabrication and closed-loop motor control implementation.",
    "We started with a multi-body dynamic model in SolidWorks to find the maximum acceleration before the bar would tip, which we calculated to be approximately 32 in/s². We also used the simulation to optimize wheel diameter, settling on 4 inches. From there we laser cut the base plate, 3D printed the wheels and axle mounts at EPIC, and wrapped the wheels in a rubber belt. Once assembled, we wrote and debugged the motor control code over several days of testing.",
    "Our first version showed significant bar wobble, which we traced to imperfections in the rubber belt causing uneven wheel rotation. We redesigned the wheels, rebuilt the cart without the belt, and re-optimized the code for the new configuration, resulting in a clean, stable run.",
], ["balance-cart/balance-cart-img-0842.jpg", ("video", "cart-sim"), "balance-cart/balance-cart-img-0821.jpg",
    ("video", "cart-v1"), "balance-cart/balance-cart-img-0841.jpg", ("video", "cart-final")])

proj("university-projects", "me-358-lab-project", "ME 358 Lab Project", "2025", [
    "This was a project for ME 358: Manufacturing Processes. Over the course of the semester we built this project in our lab sections using many different machines and processes. This included using the CNC mill and lathe, manual mill and lathe, injection molder, laser cutter and drill press.",
], ["me358/358-img-0752-2.jpg"])

proj("university-projects", "project-title-6", "The Hand Scrubber", "2025", [
    "This project developed a countertop assistive hand-washing device using a motorized brush, IR sensors, a drying fan, and a water collection system housed in an acrylic enclosure. Testing showed strong performance in usability, reliability, portability, cost, and manufacturability, with 70% hygiene effectiveness; the only missed metric was the scrap-rate cost target.",
], ["hand-scrubber/210-img-0318.jpg", "hand-scrubber/210-handscrubber.jpg", "hand-scrubber/210-img-0319.jpg",
    "hand-scrubber/210-img-0320.jpg", "hand-scrubber/210-img-0321.jpg", "hand-scrubber/210-screenshot-2025-04-25-at-11-40-59-am.jpg",
    "hand-scrubber/210-motormountcad.jpg", "hand-scrubber/210-fanmountcad.jpg", "hand-scrubber/210-sidescorell.jpg",
    "hand-scrubber/210-front-backcorell.jpg", "hand-scrubber/210-img-0314.jpg", "hand-scrubber/210-img-0315.jpg"])

proj("university-projects", "project-title-1", "Temperature Sensor", "2024", [
    "I created a Room Temperature Monitor that you can place on a wall or desk that when turned on will measure the room’s temperature and if the temperature goes out of the range of 70° F to 75° F then it will set off an alarm and a flashing red light to alert you that it is not the ideal temperature in that room. I used an Arduino powered by a 9 volt battery, and a temperature sensor that sends input to the Arduino. Then the Arduino sends the temperature to the display on a LCD screen so you can read the temperature. Additionally the Arduino will set off the alarm system described earlier. The project was successful with a couple uncontrollable (to an extent) imperfections such as the temperature sensor not perfectly indicating the temperature, and the size or weight of the contraption not being ideal.",
    "This project gave me an opportunity to progress my CAD (Onshape), TinkerCad and Arduino IDE skills, along with many other simple physical engineering practices.",
], [("wix", "c95b58_284d1e50f21b457a89a896e2e46c0201~mv2.jpg"), ("wix", "c95b58_968031a2222044898b34702c34d8b8ce~mv2.jpg")])

proj("university-projects", "project-title-5", "MATLAB Regression Learner Project", "2023", [
    "The problem that I am trying to address is what Ngozi Okidegbe looked at in her research at Boston University. I am looking at how race plays a factor in machine learning making an inherently racist algorithm when applied to mass data from Los Angeles’ crime reports since 2020. This will help the government in their policies about the courts using machine learning and algorithms in their courts to make ‘more informed’ decisions. So I will not be running an algorithm to help people, but rather an algorithm to show how it can easily emphasize things like discrimination within a system.",
], [("wix", "a7bc8e_781658c31eae4f5e808ef95c534354a7~mv2.png"), ("wix", "c95b58_efb8aa8a02d04798a3c5dd106f858192~mv2.png"),
    ("wix", "c95b58_45045c08576a4ad2b93b3507311a92be~mv2.png"), ("wix", "c95b58_4958804882184e7ca4bff98e1a5b5a71~mv2.png"),
    ("wix", "c95b58_fd225477cbd742ae8f8410dce49c8053~mv2.png"), ("wix", "c95b58_c54efe4239e34fefa4d20cc3adff986b~mv2.png")])

proj("university-projects", "project-title-3", "Python Data Analysis Project", "2023", [
    "This project explores whether people in concentrated cities in Washington tend towards electric cars more than rural areas. It was the final project of an introductory Python class.",
], [("wix", "c95b58_c040dd373ea9482fbbc461ffb71e7804~mv2.png"), ("wix", "c95b58_d191bfdb3b4a48e2934e0376c20f5a63~mv2.png"),
    ("wix", "c95b58_2ab663a46e354f74adc82cd5917e7918~mv2.png"), ("wix", "c95b58_7c325ba4e4b24c42b7fe4c517ba5e900~mv2.png")])

proj("high-school-projects", "project-title-4", "The Can Smasher", "2023", [
    "In my senior year I partnered with a friend in my class to create a machine that you can attach to the top of recycling bins to increase the efficiency of recycling.",
], ["highschool/highschool-austin-and-colin-page-0001.jpg"])

proj("high-school-projects", "project-title-2", "Carefree Skis", "2022", [
    "Junior Year of high school, I built off of my shortened sophomore year project by motorizing the set of skis from it. Motorizing these skis was with the purpose of possibly getting rid of ski lifts (and their annoying lines), while also optimizing cross country skiing.",
], ["highschool/highschool-annotated-land-skisspringproject2028229-page-0001.jpg"])

proj("high-school-projects", "the-land-skis", "The Land-Skis", "2021", [
    "Sophomore year we ended the semester with an open project and I chose to take some old skis I found and attach roller blades to them with the hope of being able to ski around my neighborhood in the summer.",
], ["highschool/highschool-land-skisspringproject-page-0001.jpg"])

PROJECTS = P
