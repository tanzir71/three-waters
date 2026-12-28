"""One entry per water. This is the file to edit: everything else follows from it.
lat, lon: the middle. half: real metres from the middle to an edge. E: the same in game metres, so half / E is how many real metres one game metre stands for.
nodes: name -> (lat, lon, what it is). They are moved to the nearest shore with enough water. fold: places that are really outside the square, put at (x, z) by hand.
level: height of the water above the sea in the elevation data. lift: how much of the real height is kept. deep: (slope of the bed, deepest).
kind: hill (steep red banks, forest) or coast (sand, mud, mangrove)."""
W = dict(
 lake=dict(lat=22.605, lon=92.230, half=14000, E=3840, level=31, lift=.50, deep=(.34, 26), kind='hill', gsw=42,
  gate=dict(side='south', x=-2805, skin='gorge'),
  nodes=dict(ReserveBazar=(22.6558, 92.1959, 'ghat'), FisheryGhat=(22.6487, 92.1846, 'landing'), Tabalchhari=(22.6393, 92.1863, 'ghat'), HangingBridge=(22.6277, 92.1900, 'bridge'), IslandKitchen=(22.6735, 92.2262, 'island'), Shuvolong=(22.7132, 92.2657, 'ghat'), ShuvolongFall=(22.7131, 92.2495, 'fall'), Berannye=(22.5711, 92.1805, 'stay'), Bargee=(22.5903, 92.1740, 'stay'), Jibtali=(22.5440, 92.2120, 'village'), Balukhali=(22.6215, 92.2300, 'village'), KaptaiJetty=(22.4990, 92.2199, 'ghat'), Bilaichhari=(22.5007, 92.3363, 'ghat')),
  sanctuary=[(22.6658, 92.1706, 'Rajban Vihar'), (22.6460, 92.1830, 'BFDC office')]),
 kuakata=dict(lat=21.765, lon=90.130, half=14000, E=3840, level=1, lift=.4, deep=(.018, 9), kind='coast', gsw=62,
  nodes=dict(Mohipur=(21.8565, 90.1226, 'landing'), Alipur=(21.8500, 90.1240, 'ghat'), KuakataBeach=(21.8130, 90.1210, 'beach'), LeburChar=(21.8352, 90.0880, 'shutki'), FatrarChar=(21.8600, 90.0650, 'mangrove'), Gangamati=(21.8034, 90.2009, 'mangrove'), KauarChar=(21.8108, 90.2280, 'crabs')),
  fold=dict(CharBijoy=(2550, 2350, 'crabs'), Andharmanik=(-640, -3180, 'river')), carve=[[(-174, -2757), (-324, -2781), (-442, -2748), (-629, -2668), (-756, -2781), (-878, -3052), (-981, -3184), (-1112, -3062), (-1238, -2879), (-1379, -2715), (-1543, -2481)]]),
 chars=dict(lat=22.030, lon=91.020, half=9000, E=1920, level=1, lift=.4, deep=(.016, 9), kind='coast', gsw=58,
  nodes=dict(NijhumDwip=(22.0433, 90.9802, 'ghat'), DeerPoint=(22.0100, 90.9720, 'mangrove'), DamarChar=(22.0150, 91.0800, 'mangrove'))),
 coxs=dict(lat=21.410, lon=91.955, half=14000, E=3840, level=2, lift=.50, deep=(.030, 24), kind='coast', gsw=62,
  gate=dict(side='north', x=1012.5, skin='gorge'),
  nodes=dict(FisheryGhat=(21.4519, 91.9690, 'landing'), Nazirartek=(21.4647, 91.9490, 'shutki'), LaboniPoint=(21.4280, 91.9680, 'beach'), Maheshkhali=(21.5190, 91.9800, 'jetty'), Darianagar=(21.3952, 91.9990, 'hills'), Himchari=(21.3558, 92.0230, 'fall')),
  fold=dict(InaniStones=(2560, 3420, 'stones'), Sonadia=(-1700, -1700, 'turtles'))))
