/* Nav Rules Field Prep quick-reference data. Every row cites its rule. Exam study only. */
(function (root) {
  "use strict";
  const data = [
    { title: "Exam modules (NMC Deck and Engineering Guide, August 2014)", head: ["Module", "Questions", "Passing score"], rows: [
      ["Q100 Rules of the Road: Inland and International", "50", "90"],
      ["Q300 Rules of the Road: Inland", "50", "90"],
      ["Q301 Rules of the Road: Inland (Limited OUPV)", "50", "80"],
      ["Q450 Navigation and Rules of the Road (Able Seaman)", "50", "70"]
    ]},
    { title: "Steering and sailing", head: ["Rule", "Key point"], rows: [
      ["Rule 5", "Proper look-out by sight and hearing and all available means, at all times"],
      ["Rule 6", "Safe speed: able to take proper and effective action and stop within an appropriate distance"],
      ["Rule 7(d)", "Risk of collision deemed to exist if the compass bearing of an approaching vessel does not appreciably change"],
      ["Rule 8", "Action positive, in ample time, large enough to be readily apparent"],
      ["Rule 9(a)", "Keep to the starboard side of a narrow channel or fairway"],
      ["Rule 13", "Overtaking: more than 22.5 degrees abaft the beam; the overtaking vessel keeps clear"],
      ["Rule 14", "Head-on: both alter to starboard and pass port to port"],
      ["Rule 15", "Crossing: the vessel with the other on her starboard side keeps out of the way"],
      ["Rule 17", "Stand-on vessel keeps course and speed; may act when the give-way vessel is not taking appropriate action"],
      ["Rule 19(e)", "Fog signal forward of the beam: reduce to the minimum speed to keep on course"]
    ]},
    { title: "Lights", head: ["Vessel", "Lights"], rows: [
      ["Power-driven underway (Rule 23)", "Masthead light(s), sidelights, sternlight"],
      ["Towing astern (Rule 24(a))", "Two masthead lights vertical (three if tow over 200 m), towing light above sternlight"],
      ["Sailing (Rule 25)", "Sidelights and sternlight; optional red over green all-round"],
      ["Trawling (Rule 26(b))", "Green over white all-round"],
      ["Fishing other than trawling (Rule 26(c))", "Red over white all-round"],
      ["Not under command (Rule 27(a))", "Two all-round red vertical"],
      ["Restricted in ability to maneuver (Rule 27(b))", "Red, white, red all-round vertical"],
      ["Constrained by draft (International Rule 28)", "Three all-round red vertical (optional)"],
      ["Pilot vessel (Rule 29)", "White over red all-round"],
      ["At anchor (Rule 30)", "All-round white forward and lower aft; one light if under 50 m"],
      ["Aground (Rule 30(d))", "Anchor lights plus two all-round red vertical"]
    ]},
    { title: "Day shapes", head: ["Vessel", "Shape"], rows: [
      ["Not under command (Rule 27(a))", "Two balls in a vertical line"],
      ["Restricted in ability to maneuver (Rule 27(b))", "Ball, diamond, ball in a vertical line"],
      ["Constrained by draft (International Rule 28)", "Cylinder"],
      ["Sailing and motoring (Rule 25(e))", "Cone, apex downward"],
      ["Fishing (Rule 26)", "Two cones, apexes together"],
      ["At anchor (Rule 30)", "One ball"],
      ["Aground (Rule 30(d))", "Three balls in a vertical line"],
      ["Tow over 200 m (Rule 24)", "Diamond"]
    ]},
    { title: "Sound signals", head: ["Signal", "Meaning"], rows: [
      ["Short blast", "About 1 second (Rule 32(b))"],
      ["Prolonged blast", "4 to 6 seconds (Rule 32(c))"],
      ["International one / two short", "Altering course to starboard / to port (International Rule 34(a))"],
      ["Inland one / two short", "I intend to leave you on my port / starboard side (Inland Rule 34(a))"],
      ["Three short", "Operating astern propulsion (Rule 34(a))"],
      ["Five or more short and rapid", "Doubt (Rule 34(d))"],
      ["One prolonged", "Bend signal (Rule 34(e)); fog signal of power-driven vessel making way (Rule 35(a))"],
      ["Two prolonged", "Power-driven vessel underway but stopped (Rule 35(b))"],
      ["One prolonged + two short", "NUC, RAM, sailing, fishing, towing or pushing (Rule 35(c))"],
      ["One prolonged + three short", "Manned vessel being towed (Rule 35(e))"],
      ["Bell 5 seconds each minute", "At anchor (Rule 35(g))"],
      ["Three strokes, bell, three strokes", "Aground (Rule 35(h))"]
    ]}
  ];
  if (typeof module !== "undefined" && module.exports) module.exports = data;
  else root.NR_REFERENCE = data;
})(typeof window !== "undefined" ? window : globalThis);
