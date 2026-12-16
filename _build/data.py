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
    "linkedin": "https://www.linkedin.com/in/bcobyrne/",
    "resume": "assets/COB_Resume.pdf",
    "domain": "www.bcobyrne.com",
    "goatcounter": "bcobyrne",  # create this code at goatcounter.com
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
    {"role": "Mechanical Engineering Intern", "org": "Acushnet Company (Titleist)", "when": "Jun – Aug 2026",
     "text": "I worked on the Aerodynamics team within Golf Ball R&D, where I invented a new aerodynamic testing "
             "process using resin printing and post-processing of golf balls. It reduced experimental tooling orders "
             "by about 15%, shortened lead time by about 35%, and lowered per-test cost from about $68 to $0.52 for "
             "reduced orders. I ran a DOE across resin material, support profile, and post-processing method, built "
             "a MATLAB script to analyze the results, and filed a U.S. provisional patent application on the process."},
    {"role": "Mechanical Engineering Intern", "org": "Acushnet Company (Titleist)", "when": "May – Aug 2025",
     "text": "I worked at the Engineering & Technology Center (ETC), designing and prototyping custom fixtures "
             "and tooling for high-volume operations, including one that cut cycle time about 20% (7.5 to 6 hours per cycle). I also identified "
             "parts to convert from machining to 3D printing, cutting lead time from 6 weeks to 1 day and "
             "saving $50 per part."},
    {"role": "Lab Assistant, Shop Floor", "org": "BU Engineering Product Innovation Center (EPIC)", "when": "May 2024 – Present",
     "text": "I train and support 150+ users each semester through the concept-to-prototype process, and I own "
             "EPIC's continuous improvement program, running root-cause analyses and implementing process "
             "changes across our 15,000 sq ft facility. I also maintain and manage one of our HAAS CNC mills: preventive "
             "maintenance, tooling, and fixturing."},
    {"role": "Mechanical Team Design & Manufacture Advisor + Flex Member", "org": "Terrier Motorsport (Formula SAE Electric)",
     "when": "Jan 2025 – Present",
     "text": "I advise the mechanical team on design and manufacturing for BU's Formula SAE Electric car, and help out wherever needed as a flex member."},
]

EDUCATION = [
    ("Boston University", "B.S. Mechanical Engineering · 3.65 GPA · Dean's List", "September 2023 – Expected May 2027"),
    ("The Athenian School", "High School", "Graduated May 2023"),
    ("Singapore American School (SAS)", "Middle School", ""),
    ("International School of Basel (ISB)", "Elementary School", ""),
]

PHOTOS_WORK = ["photos/photos-img-0161.jpg", "photos/photos-img-2950.jpg", "photos/photos-dsc5439.jpg"]
PHOTOS_OUTSIDE = ["photos/photos-1t9a8894.jpg", "photos/photos-dsc-0261.jpg", "photos/photos-img-0227.jpg"]
HEADSHOT = "photos/headshot-f26.jpg"
EDU_PHOTO = "photos/photos-240afeda-68e7-4f53-99b9-4e45037fc76c.jpg"

CATEGORIES = [
    ("personal-projects", "Personal Projects", "Things I design and machine on my own time."),
    ("epic-projects", "EPIC Projects", "Improvements I've designed and built for BU's Engineering Product Innovation Center."),
    ("university-projects", "University Projects", "Coursework projects at Boston University."),
    ("high-school-projects", "High School Projects", "Where it started: projects from The Athenian School."),
]

# media: "folder/file.jpg" = local image, ("video", "name") = local video, ("wix", id) = still on Wix,
# ("wixvideo", id, poster_id) = video still on Wix

# Quick facts shown at the top of each project page: (label, value)
FACTS = {
    "me-345-teeganizer": [("Course", "ME 345: Automation & Manufacturing Methods"),
        ("Tools", "Fusion 360 CAD/CAM, Haas CNC mills, robot arms, BUMES (CIM), AGV conveyor"),
        ("Outcome", "4 of 4 parts made and assembled automatically, 100% yield")],
    "me-460-senior-design": [("Course", "ME 460: Senior Design Capstone"),
        ("Tools", "SolidWorks, Fusion 360, MATLAB, CNC machining, 80/20 framing"), ("Status", "In progress")],
    "custom-putter": [("Type", "Personal project"), ("Team", "Solo"),
        ("Tools", "SolidWorks, Fusion 360 CAM, 3D printing, HAAS CNC mill, band saw, fly cutter on an angled vise"),
        ("Status", "In progress: 3 CAM versions done, face designs underway")],
    "chess-pawn": [("Type", "Personal project"), ("Team", "Solo"), ("Tools", "CNC ProtoTRAK lathe"), ("Outcome", "Finished pawn after several surface-finish iterations")],
    "coaster-project": [("Type", "Personal project"), ("Team", "Solo"), ("Tools", "CAD, CAM, HAAS CM-1 CNC mill, HDPE"), ("Outcome", "My first CNC mill part")],
    "stainless-business-cards": [("Type", "Personal project"), ("Team", "Solo"), ("Tools", "Surface grinder, CerMark laser marking, laser cutter"), ("Outcome", "Stainless cards I hand out at career fairs")],
    "world-cup": [("Type", "Personal project"), ("Team", "Solo"), ("Tools", "Laser cutter with rotary attachment, CorelDRAW"), ("Outcome", "Engraved glass with the flags of the 4 countries I've lived in")],
    "manual-mill-tool-chest": [("Type", "EPIC lab job"), ("Team", "Solo, with design reviews from my managers"), ("Tools", "Laser cutter"), ("Outcome", "Installed on all of EPIC's manual mills")],
    "lab-upkeep": [("Type", "EPIC lab job"), ("Team", "Solo"), ("Tools", "HAAS CNC mill, cold saw, vinyl cutter"), ("Outcome", "Ongoing ownership of shop equipment")],
    "blow-gun-hooks": [("Type", "EPIC lab job"), ("Team", "Solo, reviewed with my manager"), ("Tools", "CAD, water jet, deburring"), ("Outcome", "Installed on every manual mill in the lab")],
    "wire-edm-manual": [("Type", "EPIC lab job"), ("Team", "Solo"), ("Tools", "Wire EDM"), ("Status", "In progress: first draft done")],
    "tic-tac-toe-35-dof": [("Course", "ME 360: Electromechanical Design (final project)"),
        ("Tools", "SolidWorks, 3D printing, laser cutter, water jet, surface grinder, Arduino, MKS Base 1.0, electromagnet"), ("Outcome", "Working 3.5 DOF game-playing machine")],
    "jerk-control-cart": [("Course", "ME 360: Electromechanical Design"),
        ("Tools", "SolidWorks Motion Analysis, laser cutter, 3D printing, closed-loop motor control"), ("Outcome", "Stable run after redesigning the wheels")],
    "me-358-lab-project": [("Course", "ME 358: Manufacturing Processes"), ("Built", "Over the semester in lab sections"),
        ("Tools", "CNC mill and lathe, manual mill and lathe, injection molder, laser cutter, drill press")],
    "project-title-6": [("Course", "EK 210: Introduction to Engineering Design"),
        ("Tools", "SolidWorks, CorelDRAW, laser-cut acrylic, Arduino, IR sensors, motors"), ("Outcome", "70% hygiene effectiveness; met all targets except scrap-rate cost")],
    "project-title-1": [("Course", "EK 131"), ("Tools", "Onshape, TinkerCad, Arduino IDE, LCD, temperature sensor"), ("Outcome", "Working wall or desk monitor with alarm")],
    "project-title-5": [("Course", "EK 122"), ("Tools", "MATLAB Regression Learner"), ("Outcome", "Showed how a model can amplify bias in crime data")],
    "project-title-4": [("Type", "High school, senior year")],
    "project-title-2": [("Type", "High school, junior year"), ("Team", "Solo")],
    "the-land-skis": [("Type", "High school, sophomore year"), ("Team", "Solo")],
}

P = []
def proj(cat, slug, title, year, text, media, doc=None, stats=None, sub=None, featured=False):
    P.append({"facts": FACTS.get(slug), "cat": cat, "slug": slug, "title": title, "year": year, "text": text, "media": media, "doc": doc,
              "stats": stats, "sub": sub, "featured": featured})

proj("personal-projects", "custom-putter", "Custom Putter", "Ongoing", [
    "As someone who loves golf and machining, there was a gigantic attraction to building my own putter head. This is an ongoing project that I have been working on, taking my time with each step in the process.",
    "I started with research on different aspects of a putter: toe flow, offset, neck, loft, lie. After deciding on starting points, I got into the CAD and 3D printing for different variations, finalized a first prototype. From there I worked on dialing in the CAM for the first prototype, taking me 3 versions to get it to where I wanted. Some of the changes I made were optimizing machining time, eliminating machining lines, and experimenting with step down and tool type for the back side slope.",
    "Now I am working on different face designs, chopping the base with a band saw and using custom fly cutter setups on an angled vice. You can see my first iteration below.",
    "I can't wait to weld on the hosel and test out my self made putter once the snow melts!",
],[
    ("section", "Where it stands"), "custom-putter/putt-cover-front-iso.jpg", "custom-putter/putt-a3-img-0764.jpg", "custom-putter/putt-face-img-0791.jpg", "custom-putter/putt-face-img-0795.jpg", "custom-putter/putt-surface-img-0762.jpg",
    ("section", "Design: CAD and 3D-printed prototypes"), "custom-putter/putt-a1-putta1cad.jpg", "custom-putter/putt-a1-putta1smallcadfront.jpg", "custom-putter/putt-a1-putta1smallcadback.jpg", "custom-putter/putt-a1-img-0755.jpg", "custom-putter/putt-a1-img-0759.jpg",
    ("section", "CAM version 1"), "custom-putter/putt-a1-putterv1cam.jpg", "custom-putter/putt-a1-img-4313.jpg", "custom-putter/putt-a1-img-0374.jpg", "custom-putter/putt-a1-img-0757.jpg", "custom-putter/putt-a1-img-0758.jpg",
    ("section", "CAM version 2"), "custom-putter/putt-a2-putterv2cam.jpg", "custom-putter/putt-a2-img-0416.jpg", "custom-putter/putt-a2-img-0417.jpg", "custom-putter/putt-a2-img-0760.jpg", "custom-putter/putt-a2-img-0761.jpg",
    ("section", "CAM version 3"), "custom-putter/putt-a3-putterv3cam.jpg", "custom-putter/putt-a3-img-0475.jpg", "custom-putter/putt-a3-img-0476.jpg", "custom-putter/putt-a3-img-0477.jpg", "custom-putter/putt-a3-img-0763.jpg",
    ("section", "Face designs: band saw and fly cutter setups"), ("video", "putter-surfacing-1"), ("video", "putter-surfacing-2"), "custom-putter/putt-facing-setups-img-0778.jpg", "custom-putter/putt-facing-setups-img-0781.jpg",
    "custom-putter/putt-surface-img-0408.jpg", "custom-putter/putt-surface-img-0418.jpg", "custom-putter/putt-surface-img-0419.jpg", "custom-putter/putt-surface-img-0422.jpg"])

proj("personal-projects", "chess-pawn", "Chess Pawn", "2024", [
    "As an attempt to become more familiar with the CNC ProtoTRAK Lathe's in our lab, I built a pawn for a chess set. This required multiple attempts to get the surface finish I was hoping for and it turned out great!",
], ["chess-pawn/pawn-img-0747.jpg", "chess-pawn/pawn-img-0748.jpg", "chess-pawn/pawn-img-0741.jpg", "chess-pawn/pawn-img-0742.jpg"])

proj("personal-projects", "coaster-project", "Coaster Project", "2024", [
    "For my first project on a CNC mill, I made a multi-layered coaster from HDPE on our HAAS CM-1. This involved CAD, CAM, and CNC operation!",
],[("section", "Finished coaster"), "coaster/coaster-cover-iso.jpg", "coaster/coaster-img-0750.jpg", "coaster/coaster-img-0749.jpg", "coaster/coaster-img-0733.jpg",
    ("section", "CAD and CAM"), "coaster/coaster-coastercad.jpg", "coaster/coaster-coastercam.jpg"])

proj("personal-projects", "stainless-business-cards", "Stainless Business Cards", "2024", [
    "As an attempt to stand out at career fairs, I made stainless steel business cards to hand out. I used a surface grinder on both sides and then used CerMark Laser Marking Aerosol and our laser cutter to mark the steel.",
],[("section", "Finished cards"), "business-cards/buis-card-img-0773.jpg", "business-cards/buis-card-img-0014.jpg", "business-cards/buis-card-img-0734.jpg", ("video", "business-card"),
    ("section", "Laser marking layout"), "business-cards/buis-card-buiscardcolinboth.jpg"])

proj("personal-projects", "world-cup", "World Cup", "2024", [
    "Using a rotary roller attachment on a laser cutter, I engraved a glass with the flags of the 4 countries I have lived in. A fun challenge in this project was mapping the flags in CorelDRAW so they would be straight on the shrinking cylinder.",
], ["world-cup/glass-img-0728.jpg", "world-cup/glass-glassflagstraight.jpg", "world-cup/glass-glassflagangled.jpg", ("video", "glass")])

proj("epic-projects", "manual-mill-tool-chest", "Manual Mill Tool Chest", "2024", [
    "I was tasked with creating a tool chest system for the manual mills in EPIC that would standardize the organization and access to the different tooling. I designed initial prototypes and had design reviews with my managers, finalizing and implementing the design here on all our manual mills. I used a laser cutter to create the system.",
], ["tool-chest/tool-box-img-0743.jpg", "tool-chest/tool-box-toolsorttop.jpg", "tool-chest/tool-box-hammercorell.jpg"])

proj("epic-projects", "blow-gun-hooks", "Blow Gun Hooks", "2025", [
    "After training someone on a manual mill during work, I realized that I needed to solve the problem of hooking our blow guns on the edge of the worktable. To solve this I designed, reviewed with my manager, and implemented these hooks on every manual mill in our lab. I used a water jet to cut the material and deburred all the pieces to ensure safety for the users in our space.",
],[("section", "Installed hooks"), "blow-gun-hooks/air-holder-img-0004.jpg", "blow-gun-hooks/air-holder-img-0003.jpg",
    ("section", "Design and water jet cutting"), "blow-gun-hooks/air-holder-cad-photo.jpg", "blow-gun-hooks/air-holder-protolayout.jpg", "blow-gun-hooks/air-holder-protomake.jpg", "blow-gun-hooks/air-holder-img-0732.jpg"])

proj("epic-projects", "wire-edm-manual", "Wire EDM Manual", "Ongoing", [
    "The most expensive machine we have at EPIC is the least used. This is because a wire EDM is more intimidating than a lot of our other machines, and it is not commonly used in school projects. I took on a project at work to try and make it less intimidating by creating a manual for making a circular cut and line cut. This project is still in progress but you can see the first draft of the manual below... more coming soon!",
], ["wire-edm/wire-img-0739.jpg", "wire-edm/wire-img-0740.jpg", "wire-edm/wire-wire-edm-manual.jpg"])

proj("epic-projects", "lab-upkeep", "Lab Upkeep & Improvements", "2024 – Present", [
    "Alongside training users, lab assistants at EPIC each own a piece of the shop. These are the machines and fixes I've been responsible for.",
    "CNC mill maintenance (2025): as a second year lab assistant I got selected to do upkeep and maintenance on one of our HAAS CNC Mills. This includes keeping the coolant levels & concentration correct, the gridded fixture plate healthy, the tool box for the mill organized and complete, all the tool holders and bits operational, and general cleanliness of the space.",
    "Cold saw maintenance (2024): for my first year as a lab assistant, I was assigned to do upkeep and maintenance on our cold saw. This included maintenance of the coolant level & concentration, saw blades, and the coolant pump system.",
    "Vinyl numbering on the HAAS mills (2024): we have 5 HAAS CNC Mills in our lab. To help distinguish them, I was tasked with using our vinyl cutter to number them.",
], [("section", "HAAS CNC mill maintenance"), "cnc-mill/haas-img-0767.jpg", "cnc-mill/haas-img-0766-2.jpg", "cnc-mill/haas-img-0768.jpg",
    ("section", "Cold saw maintenance"), "cold-saw/cold-saw-img-0738.jpg",
    ("section", "Vinyl numbering on the HAAS mills"), "vinyl/vinyl-img-0737.jpg", "vinyl/vinyl-img-0735.jpg", "vinyl/vinyl-img-0736.jpg"])

proj("university-projects", "me-345-teeganizer", "Teeganizer: Automated Manufacturing Cell", "2026", [
    "For ME 345: Automation & Manufacturing Methods, our team designed a product and then manufactured and assembled it fully automatically on BU's Automated Device Manufacturing Lab (ADML) line: two Haas CNC mills, three robot arms, a conveyor with AGVs, and an assembly vise, all orchestrated through BUMES scripts.",
    "Our product is the Teeganizer, a pocket golf tee holder: a machined HDPE body with two tee slots, a finger groove and a string hole, and a clear polycarbonate lid that snaps onto three pins. Every feature was driven by the line: both parts share the 1.5 x 3 in. stock footprint so they can be clamped flat and machined from the top in a single setup, and the robot only has to lower the lid straight down onto the pins.",
    "The hardest problem was tolerance. Four robot placements at ±0.009 in. stack up to about 0.018 in. (RSS) of misalignment, but a pin clearance large enough to absorb that lets the lid fall out. We kept a tight 0.010 in. clearance for retention and added 0.02 in. chamfers on both the pin tops and the hole edges, giving 0.04 in. of radial lead-in so an off-center lid gets guided onto the pins.",
    "On the line, two mills each machine complete sets in parallel (body then lid), AGVs carry the parts to a third robot that presses the lids on, and empty pallets are routed back for reuse. We built CAM for both parts in Fusion, wrote the CIM scripts with pseudo-resource signals to coordinate four scripts sharing one assembly robot, then built CIM tables, routing diagrams, WIP/scheduling tables, and a cost model from the exported run data.",
    "The final run produced four Teeganizers with 100% assembly and functional yield (7 of 7 lids seated across all tests). We identified exactly where throughput was lost versus the theoretical maximum and how to recover it by running parallel operations and alternating machining order between the mills.",
], [("section", "The product"), ("img", "me345/final-parts.jpg", "Final machined body and clear lid"), ("img", "me345/in-use.jpg", "Teeganizer holding tees of different lengths"),
    ("img", "me345/lid-fit.jpg", "Snap fit holds with the holder upside down"), ("img", "me345/on-pallets.jpg", "Parts on their AGV pallets"),
    ("section", "Automated production run"), ("video", "teeganizer-run"), ("img", "me345/adml-layout.jpg", "ADML layout and order of operations for both lines"),
    ("section", "Design for automated assembly"), ("img", "me345/assembly-cad.jpg", "Final assembly: HDPE body and polycarbonate lid"), ("img", "me345/body-annotated.jpg", "Body: pins, slots, finger groove, string hole"),
    ("img", "me345/lid-annotated.jpg", "Lid: chamfered pin holes"), ("img", "me345/design-1-sliding-lid.jpg", "Design 1: sliding lid, dropped because the thin lid could not be clamped"),
    ("section", "CAM and machining"),
    ("img", "me345/cam-body-01.jpg", "Body 1: face pin tops"), ("img", "me345/cam-body-02.jpg", "Body 2: rough around pins"), ("img", "me345/cam-body-03.jpg", "Body 3: rough around pins"),
    ("img", "me345/cam-body-04.jpg", "Body 4: contour pins"), ("img", "me345/cam-body-05.jpg", "Body 5: pocket finger groove"), ("img", "me345/cam-body-06.jpg", "Body 6: finish groove"),
    ("img", "me345/cam-body-07.jpg", "Body 7: rough tee slots (1/4 in.)"), ("img", "me345/cam-body-08.jpg", "Body 8: finish slots"), ("img", "me345/cam-body-09.jpg", "Body 9: drill string hole"),
    ("img", "me345/cam-body-10.jpg", "Body 10: chamfer"), ("img", "me345/cam-lid-bore.jpg", "Lid 1: bore holes"), ("img", "me345/cam-lid-chamfer.jpg", "Lid 2: chamfer holes"),
    ("section", "CIM control and scheduling"), ("img", "me345/routing-cayenne.jpg", "Routing diagram, Cayenne line"), ("img", "me345/routing-paprika.jpg", "Routing diagram, Paprika line"),
    ("img", "me345/cim-cayenne.jpg", "CIM table, Cayenne line"), ("img", "me345/cim-edie.jpg", "CIM table, Paprika line")],
    doc=("assets/docs/teeganizer-final-report.pdf", "Read the full final report (PDF)"),
    stats=[("100%", "assembly and functional yield"), ("26.6 / hr", "theoretical max throughput"), ("$4.23", "manufacturing cost per unit"), ("46.6%", "manufacturing cycle effectiveness")],
    sub="ME 345 · Design, CAM, robotics, CIM, scheduling", featured=True)

proj("university-projects", "me-460-senior-design", "Senior Design: Optimizing Putter Heads", "Ongoing", [
    "My senior design capstone (ME 460) brings my custom putter work into a controlled experiment: how do putter face material and face milling geometry change how the ball comes off the face?",
    "Before building anything, we are modeling the putting system analytically: the stroke as a pendulum to get impact velocity from release angle, the collision through conservation of momentum and coefficient of restitution, and the ball's transition from skidding to pure rolling through friction. Those models give predictions for launch velocity, energy transfer, and skid distance.",
    "To test them, we are building a pendulum putting rig: a rigid arm on low-friction bearings, mounted on an 80/20 and plywood frame, with a putter head body that accepts interchangeable CNC-machined face inserts in aluminum and stainless steel at three milling levels (smooth, shallow, deep). A fixed release stop makes every stroke repeatable, and the face strikes the ball at the bottom of the arc.",
    "Ball speed will be measured from 240 fps slow-motion video, skid distance from a dry-erase mark on the ball, and total roll to the resting point, so we can compare the measured trends against the model's predictions. This project is in progress; more coming as we build and test.",
], [("section", "Concept of operations simulation"), ("video", "me460-conops-sim"),
    ("section", "Manufacturing drawings"), "me460/drawing-2.jpg", "me460/drawing-9.jpg", "me460/drawing-7.jpg", "me460/drawing-8.jpg",
    "me460/drawing-4.jpg", "me460/drawing-5.jpg", "me460/drawing-6.jpg", "me460/drawing-3.jpg", "me460/drawing-1.jpg"],
    sub="ME 460 Capstone · Analysis, rig design, CNC face inserts")

proj("university-projects", "tic-tac-toe-35-dof", "Tic-Tac-Toe (3.5 DOF)", "2026", [
    "For our final project in Electromechanical Design, we were tasked with creating a 3.5 degree of freedom system and chose to create a tic-tac-toe game.",
    "We started by designing, building, and iterating our first linear slide to make sure that we had a good starting point. Then while designing and building the remaining x and y linear slides we also planned out our board. From there we laser cut the game board out of 1/8th and 1/4th MDF, attaching it all with wood glue. Then we used the water jet and surface grinded the game pieces from 1018 steel. We chose these materials because MDF was supplied to us, and there was 1018 scrap in the machine shop we could use with our magnet. All of the brackets and the rack and pinion system were all designed in SolidWorks and 3D printed at EPIC (our machine shop).",
    "We used Arduino IDE with a MKS Base 1.0 board and an electromagnet as an end effector to pick up, hold, and then drop the game pieces.",
],[("section", "Final game"), "tic-tac-toe/ttt-final.jpg", "tic-tac-toe/ttt-top.jpg", ("video", "ttt-final-top"), ("video", "ttt-final-iso"),
    ("section", "Linear slide development"), ("video", "ttt-linear-slide"), ("video", "ttt-x-slide"), ("video", "ttt-xy-slides")])

proj("university-projects", "jerk-control-cart", "Motor Speed Control Cart", "2026", [
    "For our first group project in Electromechanical Design, we designed and built a motorized cart capable of balancing a vertical bar while accelerating. The project had two phases: a SolidWorks Motion Analysis simulation to determine system constraints, followed by physical fabrication and closed-loop motor control implementation.",
    "We started with a multi-body dynamic model in SolidWorks to find the maximum acceleration before the bar would tip, which we calculated to be approximately 32 in/s². We also used the simulation to optimize wheel diameter, settling on 4 inches. From there we laser cut the base plate, 3D printed the wheels and axle mounts at EPIC, and wrapped the wheels in a rubber belt. Once assembled, we wrote and debugged the motor control code over several days of testing.",
    "Our first version showed significant bar wobble, which we traced to imperfections in the rubber belt causing uneven wheel rotation. We redesigned the wheels, rebuilt the cart without the belt, and re-optimized the code for the new configuration, resulting in a clean, stable run.",
],[("section", "Final run"), "balance-cart/balance-cart-img-0821.jpg", ("video", "cart-final"), "balance-cart/balance-cart-img-0842.jpg",
    ("section", "SolidWorks motion simulation"), ("video", "cart-sim"),
    ("section", "Build and testing"), ("video", "cart-v1"), "balance-cart/balance-cart-img-0841.jpg"])

proj("university-projects", "me-358-lab-project", "ME 358 Lab Project", "2025", [
    "This was a project for ME 358: Manufacturing Processes. Over the course of the semester we built this project in our lab sections using many different machines and processes. This included using the CNC mill and lathe, manual mill and lathe, injection molder, laser cutter and drill press.",
], ["me358/358-img-0752-2.jpg"])

proj("university-projects", "project-title-6", "The Hand Scrubber", "2025", [
    "This project developed a countertop assistive hand-washing device using a motorized brush, IR sensors, a drying fan, and a water collection system housed in an acrylic enclosure. Testing showed strong performance in usability, reliability, portability, cost, and manufacturability, with 70% hygiene effectiveness; the only missed metric was the scrap-rate cost target.",
],[("section", "Final device"), "hand-scrubber/210-img-0318.jpg", "hand-scrubber/210-img-0319.jpg", "hand-scrubber/210-img-0320.jpg", "hand-scrubber/210-handscrubber.jpg",
    ("section", "Electronics and assembly"), "hand-scrubber/210-screenshot-2025-04-25-at-11-40-59-am.jpg", "hand-scrubber/210-img-0321.jpg", "hand-scrubber/210-img-0322.jpg", "hand-scrubber/210-img-0314.jpg", "hand-scrubber/210-img-0315.jpg",
    ("section", "CAD and laser-cut layouts"), "hand-scrubber/210-motormountcad.jpg", "hand-scrubber/210-fanmountcad.jpg", "hand-scrubber/210-sidescorell.jpg", "hand-scrubber/210-front-backcorell.jpg"])

proj("university-projects", "project-title-1", "Temperature Sensor", "2024", [
    "I created a Room Temperature Monitor that you can place on a wall or desk that when turned on will measure the room’s temperature and if the temperature goes out of the range of 70° F to 75° F then it will set off an alarm and a flashing red light to alert you that it is not the ideal temperature in that room. I used an Arduino powered by a 9 volt battery, and a temperature sensor that sends input to the Arduino. Then the Arduino sends the temperature to the display on a LCD screen so you can read the temperature. Additionally the Arduino will set off the alarm system described earlier. The project was successful with a couple uncontrollable (to an extent) imperfections such as the temperature sensor not perfectly indicating the temperature, and the size or weight of the contraption not being ideal.",
    "This project gave me an opportunity to progress my CAD (Onshape), TinkerCad and Arduino IDE skills, along with many other simple physical engineering practices.",
],[("section", "The monitor"), "temp-sensor/temp-img_0575.jpg", "temp-sensor/temp-img_0545.jpg",
    ("section", "Wiring and assembly"), "temp-sensor/temp-img_0576.jpg", "temp-sensor/temp-img_0546.jpg", "temp-sensor/temp-img_0578.jpg", "temp-sensor/temp-img_0579.jpg"], doc=("assets/docs/temperature-sensor-report.pdf", "Read the final report (PDF)"))

proj("university-projects", "project-title-5", "MATLAB Regression Learner Project", "2023", [
    "The problem that I am trying to address is what Ngozi Okidegbe looked at in her research at Boston University. I am looking at how race plays a factor in machine learning making an inherently racist algorithm when applied to mass data from Los Angeles’ crime reports since 2020. This will help the government in their policies about the courts using machine learning and algorithms in their courts to make ‘more informed’ decisions. So I will not be running an algorithm to help people, but rather an algorithm to show how it can easily emphasize things like discrimination within a system.",
], [("section", "Results"), ("img", "matlab/graph-age.jpg", "Average victim age by victim descent"),
    ("img", "matlab/graph-weapon.jpg", "Average weapon code by victim descent"),
    ("img", "matlab/pred-1.jpg", "Regression Learner predictions, model 1"), ("img", "matlab/pred-2.jpg", "Regression Learner predictions, model 2.1"),
    ("img", "matlab/pred-3.jpg", "Regression Learner predictions, model 2.1 (victim age)"),
    ("section", "Report pages"), "matlab/page-1.jpg", "matlab/page-2.jpg", "matlab/page-3.jpg", "matlab/page-4.jpg", "matlab/page-5.jpg", "matlab/page-6.jpg"],
    doc=("assets/docs/matlab-regression-report.pdf", "Read the full deliverable (PDF)"))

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
