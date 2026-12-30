# Original questions written for this site from the rule text. Correct choice is listed first.
# Each item: section, waters, topic, question, choices, explanation, citation.
O = []
def q(section, waters, topic, question, choices, explanation, citation):
    O.append(dict(section=section, waters=waters, topic=topic, question=question, choices=choices, explanation=explanation, citation=citation))

# ---------- General: Rules 1-3 ----------
q('general','international','Application','To which waters do the International Rules apply?',
 ['The high seas and all waters connected with the high seas and navigable by seagoing vessels','Only waters more than 12 miles from shore','Only the inland waters of the United States','Only waters shoreward of the demarcation lines'],
 'International Rule 1(a) applies the Rules to all vessels upon the high seas and in all waters connected therewith navigable by seagoing vessels.',
 'International Rule 1(a)')
q('general','inland','Application','To which vessels do the Inland Rules apply?',
 ['All vessels upon the inland waters of the United States, and U.S. vessels on the Canadian waters of the Great Lakes unless Canadian law conflicts','Only commercial vessels over 20 meters','Only vessels on the Western Rivers','Only vessels flying the U.S. flag, anywhere in the world'],
 'Inland Rule 1(a) applies the Inland Rules to all vessels upon the inland waters of the United States, and to vessels of the United States on the Canadian waters of the Great Lakes to the extent there is no conflict with Canadian law.',
 'Inland Rule 1(a), 33 CFR 83.01(a)')
q('general','inland','Carriage of the Rules','Under the Inland Rules, who must carry a copy of the Rules on board for ready reference?',
 ['The operator of each self-propelled vessel 12 meters or more in length','Every vessel of any size','Only vessels of 20 meters or more','Only inspected passenger vessels'],
 'Inland Rule 1(g) requires the operator of each self-propelled vessel 12 meters or more in length to carry, on board and maintain for ready reference, a copy of the Rules.',
 'Inland Rule 1(g), 33 CFR 83.01(g)')
q('general','both','Responsibility','Which statement about Rule 2 (Responsibility) is TRUE?',
 ['Nothing in the Rules excuses neglect of any precaution required by the ordinary practice of seamen or by the special circumstances of the case','Following the Rules always excuses a collision','Only the give-way vessel has responsibilities under Rule 2','Rule 2 applies only in restricted visibility'],
 'Rule 2(a) says nothing in the Rules exonerates any vessel, or her owner, master or crew, from the consequences of neglecting the Rules or neglecting any precaution required by the ordinary practice of seamen or by the special circumstances of the case.',
 'Rule 2(a)')
q('general','both','Definitions','Which of the following is a "vessel" under Rule 3?',
 ['Every description of water craft, including non-displacement craft, WIG craft and seaplanes, used or capable of being used as a means of transportation on water','Only craft propelled by machinery','Only craft of 7 meters or more','Only craft carrying cargo or passengers for hire'],
 'Rule 3(a) defines vessel as every description of water craft, including non-displacement craft, WIG craft and seaplanes, used or capable of being used as a means of transportation on water.',
 'Rule 3(a)')
q('general','both','Definitions','A vessel under sail that also has propelling machinery fitted but not in use is which of the following?',
 ['A sailing vessel','A power-driven vessel','A vessel restricted in her ability to maneuver','A vessel not under command'],
 'Rule 3(c) defines a sailing vessel as any vessel under sail provided that propelling machinery, if fitted, is not being used. Rule 3(b) defines a power-driven vessel as any vessel propelled by machinery.',
 'Rule 3(b) and 3(c)')
q('general','both','Definitions','Which vessel is NOT a "vessel engaged in fishing" under Rule 3?',
 ['A vessel fishing with trolling lines or other apparatus that does not restrict maneuverability','A vessel fishing with nets','A vessel fishing with lines that restrict maneuverability','A vessel fishing with trawls'],
 'Rule 3(d) excludes a vessel fishing with trolling lines or other fishing apparatus which do not restrict maneuverability.',
 'Rule 3(d)')
q('general','both','Definitions','What is a "vessel not under command"?',
 ['A vessel which, through some exceptional circumstance, is unable to maneuver as required by the Rules and so cannot keep out of the way of another vessel','A vessel whose steering gear is being tested in open water','A vessel restricted by the nature of her work','A vessel at anchor in a storm'],
 'Rule 3(f) defines a vessel not under command as one which, through some exceptional circumstance, is unable to maneuver as required by the Rules and is therefore unable to keep out of the way of another vessel.',
 'Rule 3(f)')
q('general','both','Definitions','When is a vessel "underway" under the Rules?',
 ['When she is not at anchor, or made fast to the shore, or aground','Only when she is moving through the water','Only when her engines are running','Only when she is outside a harbor'],
 'Rule 3(i) says underway means a vessel is not at anchor, or made fast to the shore, or aground. A vessel drifting is therefore underway.',
 'Rule 3(i)')
q('general','both','Definitions','What do the words "length" and "breadth" of a vessel mean in the Rules?',
 ['Her length overall and greatest breadth','Her length between perpendiculars and molded breadth','Her waterline length and beam at the waterline','Her registered length and registered breadth'],
 'Rule 3(j) says length and breadth mean length overall and greatest breadth.',
 'Rule 3(j)')
q('general','both','Definitions','When are vessels deemed to be "in sight of one another"?',
 ['Only when one can be observed visually from the other','When one can be detected by radar','When one can be heard','When one appears on AIS'],
 'Rule 3(k) says vessels are deemed to be in sight of one another only when one can be observed visually from the other.',
 'Rule 3(k)')
q('general','both','Definitions','Which condition is NOT listed in the Rule 3 definition of "restricted visibility"?',
 ['Darkness','Fog','Falling snow','Sandstorms'],
 'Rule 3(l) lists fog, mist, falling snow, heavy rainstorms, sandstorms, or any other similar causes. Darkness alone is not restricted visibility.',
 'Rule 3(l)')
q('general','international','Definitions','Which term is defined only in the International Rules?',
 ['Vessel constrained by her draft','Vessel restricted in her ability to maneuver','Vessel not under command','Vessel engaged in fishing'],
 'International Rule 3(h) defines a vessel constrained by her draft. The Inland Rules reserve Rule 3(h) and have no constrained-by-draft category.',
 'International Rule 3(h); Inland Rule 3(h) [Reserved]')
q('general','inland','Definitions','Which waters are the "Western Rivers" under the Inland Rules?',
 ['The Mississippi River, its tributaries, South Pass and Southwest Pass, to the demarcation lines, plus the Port Allen-Morgan City Alternate Route and part of the Atchafalaya, Old and Red Rivers','Only the Mississippi River below Baton Rouge','The Ohio, Missouri and Mississippi Rivers only above Cairo','All rivers west of the Mississippi'],
 'Inland Rule 3(n) defines Western Rivers as the Mississippi River, its tributaries, South Pass, and Southwest Pass, to the demarcation lines, and the Port Allen-Morgan City Alternate Route, and that part of the Atchafalaya River above its junction with that route including the Old River and the Red River.',
 'Inland Rule 3(n), 33 CFR 83.03(n)')

# ---------- Steering: Rules 4-19 ----------
q('steering','both','Look-out','What does Rule 5 require?',
 ['A proper look-out by sight and hearing as well as by all available means appropriate to the circumstances','A radar watch only','A look-out only at night','A look-out only in restricted visibility'],
 'Rule 5 requires every vessel at all times to maintain a proper look-out by sight and hearing as well as by all available means appropriate in the prevailing circumstances and conditions.',
 'Rule 5')
q('steering','both','Safe speed','Which factor is listed in Rule 6 for determining a safe speed?',
 ['The traffic density, including concentration of fishing vessels or any other vessels',"The vessel's fuel consumption","The crew's watch schedule","The vessel's insurance requirements"],
 'Rule 6(a)(ii) lists the traffic density including concentration of fishing vessels or any other vessels among the factors for safe speed.',
 'Rule 6(a)(ii)')
q('steering','both','Safe speed','Which additional factor applies to vessels with operational radar when determining safe speed?',
 ['The possibility that small vessels, ice and other floating objects may not be detected by radar at an adequate range','The age of the radar operator','The number of radios on board','The color of the radar display'],
 'Rule 6(b)(iv) lists the possibility that small vessels, ice and other floating objects may not be detected by radar at an adequate range.',
 'Rule 6(b)(iv)')
q('steering','both','Risk of collision','If there is any doubt whether risk of collision exists, what shall be deemed?',
 ['Such risk shall be deemed to exist','Such risk shall be deemed not to exist','The stand-on vessel decides','Risk exists only within half a mile'],
 'Rule 7(a) says if there is any doubt, such risk shall be deemed to exist.',
 'Rule 7(a)')
q('steering','both','Risk of collision','On what basis shall assumptions NOT be made when determining risk of collision?',
 ['Scanty information, especially scanty radar information','A visual bearing','A series of radar plots','Reports from a look-out'],
 'Rule 7(c) says assumptions shall not be made on the basis of scanty information, especially scanty radar information.',
 'Rule 7(c)')
q('steering','both','Action to avoid collision','What does Rule 8 say about a succession of small alterations of course or speed?',
 ['It should be avoided; alterations should be large enough to be readily apparent to the other vessel','It is preferred because it is gradual','It is required in narrow channels','It is required when using radar'],
 'Rule 8(b) says any alteration of course or speed shall, if circumstances admit, be large enough to be readily apparent to another vessel observing visually or by radar; a succession of small alterations should be avoided.',
 'Rule 8(b)')
q('steering','both','Action to avoid collision','What may a vessel do if necessary to avoid collision or allow more time to assess the situation?',
 ['Slacken her speed or take all way off by stopping or reversing her means of propulsion','Sound one prolonged blast only','Turn to port in every case','Maintain speed to keep steerage'],
 'Rule 8(e) says if necessary to avoid collision or allow more time to assess the situation, a vessel shall slacken her speed or take all way off by stopping or reversing her means of propulsion.',
 'Rule 8(e)')
q('steering','both','Narrow channels','Where shall a vessel proceeding along a narrow channel or fairway keep?',
 ['As near to the outer limit of the channel or fairway which lies on her starboard side as is safe and practicable','In the center of the channel','As near to the outer limit on her port side as is safe and practicable','On the side with the deeper water'],
 'Rule 9(a) (Inland Rule 9(a)(i)) requires a vessel proceeding along a narrow channel or fairway to keep as near to the outer limit of the channel or fairway which lies on her starboard side as is safe and practicable.',
 'Rule 9(a); Inland Rule 9(a)(i), 33 CFR 83.09(a)(i)')
q('steering','both','Narrow channels','Which vessels shall not impede the passage of a vessel that can safely navigate only within a narrow channel or fairway?',
 ['A vessel of less than 20 meters in length or a sailing vessel','Any vessel of less than 50 meters','A power-driven vessel of any length','A vessel engaged in towing'],
 'Rule 9(b) says a vessel of less than 20 meters in length or a sailing vessel shall not impede the passage of a vessel that can safely navigate only within a narrow channel or fairway.',
 'Rule 9(b)')
q('steering','both','Narrow channels','What does Rule 9 say about anchoring in a narrow channel?',
 ['Any vessel shall, if the circumstances of the case admit, avoid anchoring in a narrow channel','Anchoring is prohibited only at night','Only vessels over 50 meters may not anchor','Anchoring is allowed anywhere in a narrow channel'],
 'Rule 9(g) says any vessel shall, if the circumstances of the case admit, avoid anchoring in a narrow channel.',
 'Rule 9(g)')
q('steering','international','Narrow channels','Internationally, when does the overtaking signal in a narrow channel apply?',
 ['When overtaking can take place only if the vessel to be overtaken has to take action to permit safe passing','Whenever one vessel is overtaking another anywhere','Only when the vessels are not in sight','Only for sailing vessels'],
 'International Rule 9(e)(i) applies in a narrow channel or fairway when overtaking can take place only if the vessel to be overtaken has to take action to permit safe passing. Inland Rule 9(e)(i) applies to a power-driven vessel intending to overtake another power-driven vessel in a narrow channel.',
 'International Rule 9(e)(i)')
q('steering','international','Narrow channels','Internationally, what signal does the vessel being overtaken in a narrow channel sound if in agreement?',
 ['One prolonged, one short, one prolonged and one short blast, in that order','The same signal the overtaking vessel sounded','One short blast','Two prolonged blasts'],
 'International Rule 34(c)(ii) says the vessel about to be overtaken, acting under Rule 9(e)(i), indicates agreement by one prolonged, one short, one prolonged and one short blast, in that order. Inland, she sounds the same signal as the overtaking vessel.',
 'International Rule 34(c)(ii)')
q('steering','both','Traffic separation schemes','How shall a vessel normally join or leave a traffic lane?',
 ['At the termination of the lane; if joining or leaving from either side, at as small an angle to the traffic flow as practicable','At right angles to the lane at any point','Through the separation zone','Only from the inshore side'],
 'Rule 10(b)(iii) says a vessel shall normally join or leave a traffic lane at the termination of the lane, but when joining or leaving from either side shall do so at as small an angle to the general direction of traffic flow as practicable.',
 'Rule 10(b)(iii)')
q('steering','both','Traffic separation schemes','If a vessel is obliged to cross a traffic lane, on what heading shall she cross?',
 ['As nearly as practicable at right angles to the general direction of traffic flow','As nearly parallel to the traffic flow as practicable','At 45 degrees to the traffic flow','On any heading that is convenient'],
 'Rule 10(c) says a vessel shall, so far as practicable, avoid crossing traffic lanes but if obliged to do so shall cross on a heading as nearly as practicable at right angles to the general direction of traffic flow.',
 'Rule 10(c)')
q('steering','both','Traffic separation schemes','Which vessels may use an inshore traffic zone when they could safely use the adjacent traffic lane?',
 ['Vessels of less than 20 meters in length, sailing vessels, and vessels engaged in fishing','Any vessel under 50 meters','Only pilot vessels','No vessels'],
 'Rule 10(d)(i) says a vessel shall not use an inshore traffic zone when she can safely use the appropriate traffic lane, but vessels of less than 20 meters in length, sailing vessels, and vessels engaged in fishing may use the inshore traffic zone.',
 'Rule 10(d)(i)')
q('steering','both','Traffic separation schemes','A vessel of less than 20 meters or a sailing vessel shall not impede the safe passage of which vessel in a traffic separation scheme?',
 ['A power-driven vessel following a traffic lane','Any vessel at anchor','A vessel crossing the lane','A vessel in the separation zone'],
 'Rule 10(j) says a vessel of less than 20 meters in length or a sailing vessel shall not impede the safe passage of a power-driven vessel following a traffic lane.',
 'Rule 10(j)')
q('steering','both','Application','To which vessels do Rules 11 through 18 apply?',
 ['Vessels in sight of one another','Vessels not in sight of one another','All vessels in any condition of visibility','Only power-driven vessels'],
 'Rule 11 says Rules 11 through 18 apply to vessels in sight of one another.',
 'Rule 11')
q('steering','both','Sailing vessels','When two sailing vessels have the wind on different sides, which keeps out of the way?',
 ['The vessel which has the wind on the port side','The vessel which has the wind on the starboard side','The vessel to leeward','The faster vessel'],
 'Rule 12(a)(i) says when each has the wind on a different side, the vessel which has the wind on the port side shall keep out of the way of the other.',
 'Rule 12(a)(i)')
q('steering','both','Sailing vessels','A sailing vessel with the wind on the port side sees a vessel to windward and cannot tell which side the other has the wind on. What shall she do?',
 ['Keep out of the way of the other vessel','Hold course and speed','Sound five short blasts','Assume she is the stand-on vessel'],
 'Rule 12(a)(iii) says if a vessel with the wind on the port side sees a vessel to windward and cannot determine with certainty whether the other has the wind on the port or starboard side, she shall keep out of the way of the other.',
 'Rule 12(a)(iii)')
q('steering','both','Overtaking','When is a vessel deemed to be overtaking?',
 ['When coming up with another vessel from a direction more than 22.5 degrees abaft her beam','When coming up from any direction abaft the beam','When approaching from forward of the beam','When within half a mile of another vessel'],
 'Rule 13(b) says a vessel is deemed to be overtaking when coming up with another vessel from a direction more than 22.5 degrees abaft her beam; at night she would see only the sternlight of that vessel but neither sidelight.',
 'Rule 13(b)')
q('steering','both','Overtaking','If a vessel is in any doubt whether she is overtaking another, what shall she assume?',
 ['That she is overtaking and act accordingly','That she is the stand-on vessel','That it is a head-on situation','That it is a crossing situation'],
 'Rule 13(c) says when a vessel is in any doubt as to whether she is overtaking another, she shall assume that this is the case and act accordingly.',
 'Rule 13(c)')
q('steering','both','Overtaking','An overtaking vessel later changes bearing so that she is forward of the other vessel\'s beam. What is her duty?',
 ['She remains the overtaking vessel and must keep clear until finally past and clear','She becomes a crossing vessel and may become stand-on','She becomes the stand-on vessel','The Rules no longer apply'],
 'Rule 13(d) says any later alteration of bearing shall not make the overtaking vessel a crossing vessel or relieve her of the duty of keeping clear until she is finally past and clear.',
 'Rule 13(d)')
q('steering','both','Head-on situation','When two power-driven vessels meet head-on so as to involve risk of collision, what shall each do?',
 ['Alter course to starboard so that each passes on the port side of the other','Alter course to port so that each passes on the starboard side of the other','The smaller vessel turns and the larger holds course','Both stop engines'],
 'Rule 14(a) says each shall alter her course to starboard so that each shall pass on the port side of the other.',
 'Rule 14(a)')
q('steering','both','Head-on situation','If a vessel is in any doubt whether a head-on situation exists, what shall she do?',
 ['Assume that it does exist and act accordingly','Assume it is a crossing situation','Wait for a whistle signal','Maintain course until within half a mile'],
 'Rule 14(c) says when a vessel is in any doubt as to whether a head-on situation exists she shall assume that it does exist and act accordingly.',
 'Rule 14(c)')
q('steering','inland','Head-on situation','On the Great Lakes or Western Rivers, which power-driven vessel has the right-of-way when meeting head-on?',
 ['The vessel proceeding downbound with a following current','The vessel proceeding upbound against the current','The larger vessel','The vessel on the starboard side of the channel'],
 'Inland Rule 14(d) says a power-driven vessel operating on the Great Lakes, Western Rivers, or waters specified by the Secretary, and proceeding downbound with a following current, shall have the right-of-way over an upbound vessel, propose the manner of passage, and initiate the maneuvering signals.',
 'Inland Rule 14(d), 33 CFR 83.14(d)')
q('steering','both','Give-way vessel','What does Rule 16 require of a vessel directed to keep out of the way?',
 ['So far as possible, take early and substantial action to keep well clear','Wait until the stand-on vessel signals','Make small course changes','Reduce speed only'],
 'Rule 16 says every vessel directed to keep out of the way of another shall, so far as possible, take early and substantial action to keep well clear.',
 'Rule 16')
q('steering','both','Stand-on vessel','When collision cannot be avoided by the give-way vessel alone, what shall the stand-on vessel do?',
 ['Take such action as will best aid to avoid collision','Keep course and speed regardless','Sound five blasts and hold course','Always turn to port'],
 'Rule 17(b) says when the vessel required to keep course and speed finds herself so close that collision cannot be avoided by the action of the give-way vessel alone, she shall take such action as will best aid to avoid collision.',
 'Rule 17(b)')
q('steering','both','Responsibilities between vessels','A power-driven vessel underway shall keep out of the way of all of the following EXCEPT which?',
 ['A vessel that is overtaking her','A vessel not under command','A vessel restricted in her ability to maneuver','A vessel engaged in fishing'],
 'Rule 18(a) requires a power-driven vessel underway to keep out of the way of a vessel not under command, a vessel restricted in her ability to maneuver, a vessel engaged in fishing, and a sailing vessel. Rule 13 requires any overtaking vessel to keep out of the way of the vessel being overtaken, so the vessel being overtaken does not give way to the vessel overtaking her.',
 'Rule 18(a); Rule 13(a)')
q('steering','both','Responsibilities between vessels','A vessel engaged in fishing, when underway, shall so far as possible keep out of the way of which vessels?',
 ['A vessel not under command and a vessel restricted in her ability to maneuver','A sailing vessel and a power-driven vessel','Only a vessel not under command','All other vessels'],
 'Rule 18(c) says a vessel engaged in fishing when underway shall, so far as possible, keep out of the way of a vessel not under command and a vessel restricted in her ability to maneuver.',
 'Rule 18(c)')
q('steering','both','Responsibilities between vessels','How shall a WIG craft operating on the water surface comply with the steering and sailing rules?',
 ['As a power-driven vessel','As a seaplane','As a vessel not under command','It is exempt from the Rules'],
 'Rule 18(f)(ii) says a WIG craft operating on the water surface shall comply with the Rules of that Part as a power-driven vessel.',
 'Rule 18(f)(ii)')
q('steering','international','Constrained by draft','How shall a vessel constrained by her draft navigate?',
 ['With particular caution, having full regard to her special condition','As a vessel not under command','With the right of way over all vessels','At maximum speed to clear the channel'],
 'International Rule 18(d)(ii) says a vessel constrained by her draft shall navigate with particular caution having full regard to her special condition.',
 'International Rule 18(d)(ii)')
q('steering','both','Restricted visibility','To which vessels does Rule 19 apply?',
 ['Vessels not in sight of one another when navigating in or near an area of restricted visibility','All vessels at night','Vessels in sight of one another in fog','Only vessels with radar'],
 'Rule 19(a) says the Rule applies to vessels not in sight of one another when navigating in or near an area of restricted visibility.',
 'Rule 19(a)')
q('steering','both','Restricted visibility','When taking avoiding action in restricted visibility for a vessel detected by radar alone, which alteration shall be avoided so far as possible?',
 ['An alteration of course toward a vessel abeam or abaft the beam','An alteration of course to starboard for a vessel forward of the beam','A reduction in speed','An alteration of course to starboard for a vessel being overtaken'],
 'Rule 19(d)(ii) says an alteration of course toward a vessel abeam or abaft the beam shall so far as possible be avoided. Rule 19(d)(i) says the same for an alteration to port for a vessel forward of the beam, other than a vessel being overtaken.',
 'Rule 19(d)')

# ---------- Lights and shapes: Rules 20-31 ----------
q('lights','both','Application','When shall the Rules concerning lights be complied with?',
 ['From sunset to sunrise, and also in restricted visibility by day if the lights are carried','Only at night in clear weather','Only when other vessels are in sight','Only outside harbors'],
 'Rule 20(b) says the Rules concerning lights shall be complied with from sunset to sunrise. Rule 20(c) says the prescribed lights shall, if carried, also be exhibited from sunrise to sunset in restricted visibility.',
 'Rule 20(b)-(c)')
q('lights','both','Application','When shall the Rules concerning shapes be complied with?',
 ['By day','Only at night','Only in restricted visibility','Only when at anchor'],
 'Rule 20(d) says the Rules concerning shapes shall be complied with by day.',
 'Rule 20(d)')
q('lights','inland','Application',"Under the Inland Rules, when may a vessel's navigation lights and shapes be lowered?",
 ['If necessary to pass under a bridge','Only in port','Only during daylight','Never'],
 "Inland Rule 20(f) says a vessel's navigation lights and shapes may be lowered if necessary to pass under a bridge. The International Rules have no paragraph (f).",
 'Inland Rule 20(f), 33 CFR 83.20(f)')
q('lights','both','Definitions','Over what arc does a masthead light show?',
 ['225 degrees, from right ahead to 22.5 degrees abaft the beam on either side','360 degrees','135 degrees','112.5 degrees'],
 'Rule 21(a) defines a masthead light as a white light showing an unbroken light over an arc of 225 degrees, from right ahead to 22.5 degrees abaft the beam on either side.',
 'Rule 21(a)')
q('lights','both','Definitions','Over what arc does each sidelight show?',
 ['112.5 degrees, from right ahead to 22.5 degrees abaft the beam on its side','225 degrees','135 degrees','180 degrees'],
 'Rule 21(b) says sidelights are a green light on the starboard side and a red light on the port side, each showing over an arc of 112.5 degrees from right ahead to 22.5 degrees abaft the beam on its respective side.',
 'Rule 21(b)')
q('lights','both','Definitions','What color is a towing light?',
 ['Yellow','White','Red','Green'],
 'Rule 21(d) defines a towing light as a yellow light having the same characteristics as the sternlight.',
 'Rule 21(d)')
q('lights','both','Definitions','What is the flash rate of a "flashing light" under Rule 21?',
 ['120 flashes or more per minute','50 to 70 flashes per minute','60 flashes per minute','20 flashes per minute'],
 'Rule 21(f) defines a flashing light as a light flashing at regular intervals at a frequency of 120 flashes or more per minute.',
 'Rule 21(f)')
q('lights','both','Visibility of lights','What is the minimum visible range of a masthead light on a vessel of 50 meters or more?',
 ['6 miles','5 miles','3 miles','2 miles'],
 'Rule 22(a) requires a masthead light on a vessel of 50 meters or more to be visible at 6 miles.',
 'Rule 22(a)')
q('lights','both','Visibility of lights','What is the minimum visible range of the sidelights on a vessel of less than 12 meters?',
 ['1 mile','2 miles','3 miles','0.5 mile'],
 'Rule 22(c) requires sidelights on a vessel of less than 12 meters to be visible at 1 mile.',
 'Rule 22(c)')
q('lights','both','Power-driven vessels','Which lights shall a power-driven vessel underway exhibit?',
 ['A masthead light forward, a second masthead light abaft and higher (optional under 50 meters), sidelights, and a sternlight','Sidelights and a sternlight only','Two all-round white lights','A masthead light and sidelights only'],
 'Rule 23(a) requires a masthead light forward; a second masthead light abaft of and higher than the forward one, which a vessel of less than 50 meters is not obliged to exhibit; sidelights; and a sternlight.',
 'Rule 23(a)')
q('lights','both','Power-driven vessels','What additional light does an air-cushion vessel operating in the non-displacement mode exhibit?',
 ['An all-round flashing yellow light','An all-round flashing red light','A flashing blue light','Two all-round red lights'],
 'Rule 23(b) requires an air-cushion vessel operating in the non-displacement mode to exhibit an all-round flashing yellow light in addition to the Rule 23(a) lights.',
 'Rule 23(b)')
q('lights','both','Power-driven vessels','What additional light does a WIG craft exhibit when taking off, landing and in flight near the surface?',
 ['A high intensity all-round flashing red light','An all-round flashing yellow light','A flashing blue light','Three all-round red lights'],
 'Rule 23(c) requires a WIG craft, only when taking off, landing and in flight near the surface, to exhibit a high intensity all-round flashing red light in addition to the Rule 23(a) lights.',
 'Rule 23(c)')
q('lights','both','Power-driven vessels','What lights may a power-driven vessel of less than 12 meters exhibit instead of the full Rule 23(a) lights?',
 ['An all-round white light and sidelights','A sternlight only','Sidelights only','An all-round red light'],
 'Rule 23(d) (International Rule 23(d)(i)) allows a power-driven vessel of less than 12 meters to exhibit an all-round white light and sidelights in lieu of the lights prescribed in paragraph (a).',
 'Rule 23(d); International Rule 23(d)(i)')
q('lights','both','Towing and pushing','How many masthead lights in a vertical line does a power-driven vessel towing astern exhibit when the length of the tow exceeds 200 meters?',
 ['Three','Two','Four','One'],
 'Rule 24(a) requires two masthead lights in a vertical line, and three such lights when the length of the tow, from the stern of the towing vessel to the after end of the tow, exceeds 200 meters.',
 'Rule 24(a)')
q('lights','inland','Towing and pushing','Under the Inland Rules, which lights does a power-driven vessel pushing ahead or towing alongside exhibit at the stern (except a composite unit)?',
 ['Two towing lights in a vertical line','A sternlight only','A towing light above the sternlight','Two all-round white lights'],
 'Inland Rule 24(c)(iii) requires two towing lights in a vertical line. International Rule 24(c)(iii) requires a sternlight instead.',
 'Inland Rule 24(c)(iii), 33 CFR 83.24(c)(iii)')
q('lights','international','Towing and pushing','Under the International Rules, which light does a power-driven vessel pushing ahead or towing alongside exhibit at the stern (except a composite unit)?',
 ['A sternlight','Two towing lights in a vertical line','A special flashing light','No light at the stern'],
 'International Rule 24(c)(iii) requires a sternlight. Inland Rule 24(c)(iii) requires two towing lights in a vertical line.',
 'International Rule 24(c)(iii)')
q('lights','international','Towing and pushing','Internationally, what lights does a vessel being pushed ahead, not part of a composite unit, exhibit?',
 ['Sidelights at the forward end','Sidelights and a special flashing light','Sidelights and a sternlight','An all-round white light'],
 'International Rule 24(f)(i) requires sidelights at the forward end. Inland Rule 24(f)(i) adds a special flashing light.',
 'International Rule 24(f)(i)')
q('lights','both','Towing and pushing','What day shape does a vessel or object being towed exhibit when the length of the tow exceeds 200 meters?',
 ['A diamond shape where it can best be seen','A black ball','A cone apex down','A cylinder'],
 'Rule 24(e) requires a diamond shape where it can best be seen when the length of the tow exceeds 200 meters.',
 'Rule 24(e)')
q('lights','both','Sailing vessels','What optional lights may a sailing vessel underway show at or near the top of the mast?',
 ['Two all-round lights in a vertical line, the upper red and the lower green','Two all-round lights, the upper green and the lower white','Two all-round red lights','An all-round yellow light'],
 'Rule 25(c) allows a sailing vessel underway to exhibit, in addition to sidelights and sternlight, two all-round lights in a vertical line, the upper being red and the lower green. They may not be shown with the combined lantern.',
 'Rule 25(c)')
q('lights','both','Sailing vessels','What day shape does a vessel proceeding under sail while also propelled by machinery exhibit?',
 ['A conical shape, apex downward, forward','A black ball forward','A diamond shape','A cylinder'],
 'Rule 25(e) requires a conical shape, apex downward, forward. Under the Inland Rules a vessel of less than 12 meters is not required to exhibit this shape, but may do so.',
 'Rule 25(e)')
q('lights','both','Fishing vessels','Which lights does a vessel engaged in trawling exhibit?',
 ['Two all-round lights in a vertical line, the upper green and the lower white','Two all-round lights in a vertical line, the upper red and the lower white','Two all-round red lights','A white light over a red light'],
 'Rule 26(b) requires two all-round lights in a vertical line, the upper being green and the lower white, or two cones apexes together.',
 'Rule 26(b)')
q('lights','both','Fishing vessels','Which lights does a vessel engaged in fishing other than trawling exhibit?',
 ['Two all-round lights in a vertical line, the upper red and the lower white','Two all-round lights in a vertical line, the upper green and the lower white','Two all-round green lights','A red light over a green light'],
 'Rule 26(c) requires two all-round lights in a vertical line, the upper being red and the lower white.',
 'Rule 26(c)')
q('lights','both','Fishing vessels','When a fishing vessel other than a trawler has outlying gear extending more than 150 meters horizontally, what does it show in the direction of the gear?',
 ['An all-round white light, or a cone apex upward by day','An all-round red light','A diamond shape','Two green lights'],
 'Rule 26(c) requires an all-round white light or a cone apex upward in the direction of the gear when outlying gear extends more than 150 meters horizontally.',
 'Rule 26(c)')
q('lights','both','Not under command','Which lights does a vessel not under command exhibit?',
 ['Two all-round red lights in a vertical line','Three all-round red lights in a vertical line','Two all-round white lights','A red light over a white light'],
 'Rule 27(a) requires two all-round red lights in a vertical line, and by day two balls in a vertical line.',
 'Rule 27(a)')
q('lights','both','Restricted ability to maneuver','Which lights does a vessel restricted in her ability to maneuver exhibit (except mine clearance)?',
 ['Three all-round lights in a vertical line, red, white, red','Three all-round red lights in a vertical line','Two all-round red lights','Red over green over red'],
 'Rule 27(b) requires three all-round lights in a vertical line, the highest and lowest red and the middle white. By day, ball, diamond, ball.',
 'Rule 27(b)')
q('lights','both','Dredging','On a dredge restricted in her ability to maneuver, what marks the side on which another vessel may pass, when an obstruction exists?',
 ['Two all-round green lights, or two diamonds by day, in a vertical line','Two all-round red lights, or two balls by day','One all-round white light','A flashing yellow light'],
 'Rule 27(d) requires two all-round green lights or two diamonds in a vertical line to indicate the side on which another vessel may pass. The obstruction side is marked by two all-round red lights or two balls.',
 'Rule 27(d)')
q('lights','both','Mine clearance','How close does the mine clearance signal warn other vessels not to approach?',
 ['Within 1000 meters','Within 500 meters','Within 100 meters','Within 2 miles'],
 'Rule 27(f) requires three all-round green lights or three balls, indicating that it is dangerous for another vessel to approach within 1000 meters of the mine clearance vessel.',
 'Rule 27(f)')
q('lights','international','Constrained by draft','Which optional lights may a vessel constrained by her draft exhibit, in addition to the Rule 23 lights?',
 ['Three all-round red lights in a vertical line','Three all-round lights, red, white, red','Two all-round red lights','A flashing red light'],
 'International Rule 28 allows a vessel constrained by her draft to exhibit three all-round red lights in a vertical line, or a cylinder by day.',
 'International Rule 28')
q('lights','both','Pilot vessels','Which lights does a vessel engaged on pilotage duty exhibit at or near the masthead?',
 ['Two all-round lights in a vertical line, the upper white and the lower red','Two all-round lights, the upper red and the lower white','Two all-round red lights','A white light over a green light'],
 'Rule 29(a) requires at or near the masthead two all-round lights in a vertical line, the upper being white and the lower red.',
 'Rule 29(a)')
q('lights','both','Anchored vessels','Where does a vessel at anchor exhibit her anchor lights?',
 ['An all-round white light in the fore part, and another at or near the stern and lower than the forward one','One all-round red light forward','Two all-round white lights at the stern','A masthead light and sternlight'],
 'Rule 30(a) requires, in the fore part, an all-round white light or one ball, and at or near the stern and at a lower level, an all-round white light.',
 'Rule 30(a)')
q('lights','both','Anchored vessels','Which vessel at anchor may exhibit a single all-round white light where it can best be seen instead of the two anchor lights?',
 ['A vessel of less than 50 meters in length','A vessel of less than 100 meters','Any vessel at anchor','Only a vessel of less than 7 meters'],
 'Rule 30(b) says a vessel of less than 50 meters in length may exhibit an all-round white light where it can best be seen instead of the lights prescribed in paragraph (a).',
 'Rule 30(b)')
q('lights','both','Vessels aground','Which additional lights does a vessel aground exhibit?',
 ['Two all-round red lights in a vertical line','Three all-round red lights in a vertical line','Two all-round white lights','A flashing yellow light'],
 'Rule 30(d) requires the anchor lights and, in addition, two all-round red lights in a vertical line, and by day three balls in a vertical line.',
 'Rule 30(d)')
q('lights','both','Vessels aground','Which vessel aground is not required to exhibit the two red lights or three balls?',
 ['A vessel of less than 12 meters in length','A vessel of less than 20 meters','A vessel of less than 50 meters','A sailing vessel'],
 'Rule 30(f) says a vessel of less than 12 meters in length when aground shall not be required to exhibit the lights or shapes prescribed in Rule 30(d).',
 'Rule 30(f)')
q('lights','both','Shapes','What color are the shapes required by the Rules?',
 ['Black','Red','Orange','White'],
 'Annex I, 33 CFR 84.06(a), says shapes shall be black.',
 'Annex I, 33 CFR 84.06(a)')

# ---------- Sound and light signals: Rules 32-37 ----------
q('sound','both','Equipment','At what minimum length must a vessel be provided with a bell in addition to a whistle?',
 ['20 meters','12 meters','50 meters','100 meters'],
 'Rule 33(a) requires a whistle on a vessel of 12 meters or more, a bell in addition on a vessel of 20 meters or more, and a gong in addition on a vessel of 100 meters or more.',
 'Rule 33(a)')
q('sound','international','Maneuvering signals','Internationally, what does one short blast mean?',
 ['I am altering my course to starboard','I intend to leave you on my port side','I am altering my course to port','I am operating astern propulsion'],
 'International Rule 34(a) says one short blast means "I am altering my course to starboard." Inland, one short blast means "I intend to leave you on my port side."',
 'International Rule 34(a)')
q('sound','international','Maneuvering signals','Internationally, when may a power-driven vessel underway sound maneuvering signals?',
 ['When vessels are in sight of one another and she is maneuvering as authorized or required by the Rules','Only within half a mile','Only in narrow channels','Only in restricted visibility'],
 'International Rule 34(a) applies when vessels are in sight of one another. Inland Rule 34(a) applies when power-driven vessels are in sight of one another and meeting or crossing within half a mile.',
 'International Rule 34(a)')
q('sound','inland','Maneuvering signals','Inland, within what distance do power-driven vessels meeting or crossing exchange maneuvering signals?',
 ['Within half a mile of each other','Within one mile','Within two miles','At any distance in sight'],
 'Inland Rule 34(a) applies when power-driven vessels are in sight of one another and meeting or crossing at a distance within half a mile of each other.',
 'Inland Rule 34(a), 33 CFR 83.34(a)')
q('sound','both','Maneuvering signals','What does three short blasts mean?',
 ['I am operating astern propulsion','I am in doubt as to your intentions','I intend to overtake you','I am altering course to port'],
 'Rule 34(a) says three short blasts mean "I am operating astern propulsion."',
 'Rule 34(a)')
q('sound','both','Doubt signal','What signal does a vessel in doubt about another vessel\'s intentions sound?',
 ['At least five short and rapid blasts','Three short blasts','Two prolonged blasts','One prolonged blast'],
 'Rule 34(d) says the vessel in doubt shall immediately indicate such doubt by giving at least five short and rapid blasts on the whistle.',
 'Rule 34(d)')
q('sound','inland','Leaving berth','Inland, what signal shall a power-driven vessel sound when leaving a dock or berth?',
 ['One prolonged blast','One short blast','Three short blasts','Two prolonged blasts'],
 'Inland Rule 34(g) says when a power-driven vessel is leaving a dock or berth, she shall sound one prolonged blast. The International Rules have no paragraph (g).',
 'Inland Rule 34(g), 33 CFR 83.34(g)')
q('sound','both','Restricted visibility','What is the fog signal of a power-driven vessel making way through the water?',
 ['One prolonged blast at intervals of not more than 2 minutes','Two prolonged blasts at intervals of not more than 2 minutes','One prolonged followed by two short blasts','One short blast every minute'],
 'Rule 35(a) requires one prolonged blast at intervals of not more than 2 minutes.',
 'Rule 35(a)')
q('sound','both','Restricted visibility','What is the fog signal of a power-driven vessel underway but stopped and making no way?',
 ['Two prolonged blasts in succession, about 2 seconds apart, at intervals of not more than 2 minutes','One prolonged blast every 2 minutes','One prolonged followed by two short blasts','Ringing a bell for 5 seconds'],
 'Rule 35(b) requires two prolonged blasts in succession with an interval of about 2 seconds between them, at intervals of not more than 2 minutes.',
 'Rule 35(b)')
q('sound','both','Restricted visibility','Which vessel sounds one prolonged followed by two short blasts in restricted visibility?',
 ['A sailing vessel','A power-driven vessel making way','A vessel at anchor','A manned vessel being towed'],
 'Rule 35(c) requires one prolonged followed by two short blasts from a vessel not under command, a vessel restricted in her ability to maneuver, a sailing vessel, a vessel engaged in fishing, and a vessel engaged in towing or pushing another vessel. Internationally, a vessel constrained by her draft is also included.',
 'Rule 35(c)')
q('sound','international','Restricted visibility','Internationally, which vessel at anchor sounds one prolonged followed by two short blasts instead of the anchor bell signal?',
 ['A vessel engaged in fishing, when at anchor','Any vessel at anchor under 50 meters','A pilot vessel at anchor','A vessel aground'],
 'International Rule 35(d) says a vessel engaged in fishing, when at anchor, and a vessel restricted in her ability to maneuver when carrying out her work at anchor, sound the Rule 35(c) signal instead of the anchor signal. Inland Rule 35(d) is reserved because Inland Rule 35(c) already covers fishing and restricted-maneuverability vessels whether underway or at anchor.',
 'International Rule 35(d)')
q('sound','both','Restricted visibility','What is the fog signal of a vessel aground, in addition to the bell signal?',
 ['Three separate and distinct strokes on the bell immediately before and after the rapid ringing of the bell','One prolonged blast','Three short blasts on the whistle','A gong sounded continuously'],
 'Rule 35(h) requires the bell signal and, if required, the gong signal, and in addition three separate and distinct strokes on the bell immediately before and after the rapid ringing of the bell.',
 'Rule 35(h)')
q('sound','both','Restricted visibility','What identity signal may a pilot vessel on pilotage duty sound in restricted visibility, in addition to her other fog signals?',
 ['Four short blasts','Two short blasts','One prolonged and one short blast','Five short blasts'],
 'Rule 35(k) says a pilot vessel engaged on pilotage duty may sound an identity signal consisting of four short blasts.',
 'Rule 35(k)')
q('sound','international','Attracting attention','Which light should be avoided when attracting the attention of another vessel under International Rule 36?',
 ['High intensity intermittent or revolving lights, such as strobe lights','A searchlight directed at the danger','A light that cannot be mistaken for an aid to navigation','A deck light'],
 'International Rule 36 says any light used to attract attention shall be such that it cannot be mistaken for any aid to navigation, and the use of high intensity intermittent or revolving lights, such as strobe lights, shall be avoided.',
 'International Rule 36')
q('sound','both','Distress signals','Which of the following is a distress signal?',
 ['The spoken word "Mayday" sent by radiotelephony','Five short blasts on the whistle','One prolonged blast','Four short blasts'],
 'Annex IV, 33 CFR 87.01(e), lists a signal sent by radiotelephony consisting of the spoken word "Mayday" as a distress signal.',
 'Rule 37 and Annex IV, 33 CFR 87.01(e)')
q('sound','both','Distress signals','Which of the following day signals is a distress signal?',
 ['A square flag having above or below it a ball or anything resembling a ball','A cone apex downward','Two balls in a vertical line','A diamond shape'],
 'Annex IV, 33 CFR 87.01(g), lists a signal consisting of a square flag having above or below it a ball or anything resembling a ball.',
 'Rule 37 and Annex IV, 33 CFR 87.01(g)')
q('sound','both','Distress signals','Rockets or shells throwing stars of which color are a distress signal?',
 ['Red','Green','White','Yellow'],
 'Annex IV, 33 CFR 87.01(c), lists rockets or shells, throwing red stars fired one at a time at short intervals.',
 'Rule 37 and Annex IV, 33 CFR 87.01(c)')
