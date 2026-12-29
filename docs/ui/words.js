// The menu in Bangla. The game thinks and draws in English; just before a word goes on the page, turn() looks here for the Bangla one. A line that is not here stays English: that is what people say at the landings, and it waits for somebody who grew up with the language.
// To correct a line, change it here. Nothing else depends on it.
import { FISH, BAIT } from '../src/sim/species.js'; import { PLACES, RUNS } from '../src/sim/places.js'; import { GOODS, GUESTS, OLD } from '../src/sim/jobs.js'; import { RODS } from '../src/sim/fight.js'; import { THROW, LONG } from '../src/sim/nets.js'; import { ICE, EXTRAS } from '../src/sim/skipper.js'; import { MONTHS, BN } from '../src/sim/calendar.js'; import { PAINTS, PROWS } from '../src/sim/paint.js';
export const LANG = { bn: false, miss: null };
const D = {}, E = {}, low = (s) => s.toLowerCase().replace(/\s+/g, ' ').replace(/[.]$/, ''), put = (en, bn) => { if (!en || !bn) return; D[low(en)] ??= bn; E[bn] ??= en; };
export const digits = (s) => String(s).replace(/\d/g, (c) => '০১২৩৪৫৬৭৮৯'[c]);
for (const L of [FISH, BAIT, GOODS, GUESTS, RODS, THROW, LONG, ICE, EXTRAS, PAINTS, PROWS, ...Object.values(PLACES), ...Object.values(OLD)]) for (const q of Object.values(L)) put(q.name, q.bn);
MONTHS.forEach((m, i) => put(m, BN[i]));
/** English | Bangla, one on each line */
const LIST = `
Three Waters|তিন জল
Kaptai Lake|কাপ্তাই হ্রদ
Kuakata|কুয়াকাটা
The chars|চর
Cox’s Bazar|কক্সবাজার
Kaptai Lake, Kuakata, Cox’s Bazar. One boat|কাপ্তাই হ্রদ, কুয়াকাটা, কক্সবাজার। একটাই নৌকা
Giant trevally|জায়ান্ট ট্রেভ্যালি
A turtle|একটি কচ্ছপ
Go fishing|মাছ ধরতে চলুন
Go|চলুন
Settings|সেটিংস
Map|মানচিত্র
Pause|বিরতি
Paused|বিরতি
Sail on|এগিয়ে চলুন
Fish book|মাছের খাতা
Fish|মাছ
Biggest|সবচেয়ে বড়
Earned|আয়
Saved on this device a moment ago|এইমাত্র এই যন্ত্রে রাখা হলো
This browser keeps no save. The game goes on until you close it|এই ব্রাউজারে খেলা জমা থাকে না। বন্ধ করা পর্যন্ত খেলা চলবে
Where to?|কোথায় যাবেন?
Show the way|পথ দেখান
Go there now|এখনই যান
Close|বন্ধ
Done|হয়েছে
Reset|আগের মতো
Credits|কৃতজ্ঞতা
Look and feel|দেখা আর খেলা
Picture|ছবি
Low|কম
Medium|মাঝারি
High|বেশি
Best for this computer|এই যন্ত্রের জন্য যা ভালো
Speed blur|গতির ঝাপসা
Things rushing past streak|পাশ দিয়ে যা ছোটে, তা রেখা হয়ে যায়
Lens blur|লেন্সের ঝাপসা
The far bank goes soft|দূরের পাড় নরম দেখায়
Drops on the lens|লেন্সে বৃষ্টির ফোঁটা
Only when it rains|শুধু বৃষ্টির সময়
Camera sway|ক্যামেরার দোলা
Off if you feel sick|মাথা ঘুরলে বন্ধ রাখুন
Keep going|নিজে চলা
The engine stays on, you only steer|ইঞ্জিন চলতেই থাকে, আপনি শুধু হাল ধরেন
Easy reel|সহজ হুইল
Line gives by itself when it jumps|মাছ লাফ দিলে সুতা নিজেই ঢিল হয়
Text size|লেখার আকার
All words, also on the water|সব লেখা, পানির উপরেও
Language|ভাষা
Names stay in Bangla too|নাম দুই ভাষাতেই থাকে
On|চালু
Off|বন্ধ
Normal|সাধারণ
Large|বড়
Very large|আরও বড়
Turn your phone sideways|ফোনটা আড়াআড়ি ধরুন
Hold the arrow up to go|চলতে উপরের তীর চেপে ধরুন
Hold the right pad to go|চলতে ডান দিকের বোতাম চেপে ধরুন
Sound|শব্দ
Change|বদলান
Bait|টোপ
Rod|ছিপ
Long net|লম্বা জাল
Finish|শেষ
Haul|টানুন
Drop|ফেলুন
Give|ঢিল দিন
Reel|গোটান
Now|এখন
Now!|এখন!
Net it|জালে তুলুন
Reel in|গুটিয়ে আনুন
Let go|ছেড়ে দিন
Give line|সুতা ছাড়ুন
It runs|ছুটছে
Now reel|এবার গোটান
Again!|আবার!
Keep it|রাখুন
Let it go|ছেড়ে দিন
Free it|মুক্ত করুন
Not now|এখন না
All right|ঠিক আছে
Fresh|তাজা
Still good|এখনও ভালো
Sell it soon|তাড়াতাড়ি বেচুন
not so fresh|তেমন তাজা না
ready|তৈরি
still out|এখনও পানিতে
Ride over the dam|বাঁধ পার হোন
Slower, it tangles|আস্তে, জাল জড়িয়ে যাচ্ছে
Straight, and not too fast|সোজা চলুন, খুব জোরে না
Bring her home|ঘরে ফিরুন
To the landing|ঘাটের দিকে
Rain here all day|এখানে সারা দিন বৃষ্টি
Rain|বৃষ্টি
Gold|সোনা
Silver|রুপা
Bronze|ব্রোঞ্জ
Against the clock. Nobody has seen you try yet|ঘড়ির সঙ্গে পাল্লা। আপনাকে এখনও কেউ চেষ্টা করতে দেখেনি
Four minutes. The heaviest fish wins|চার মিনিট। সবচেয়ে ভারী মাছ জিতবে
Four minutes. Heaviest fish wins|চার মিনিট। সবচেয়ে ভারী মাছ জিতবে
First at the landing. Early boats get the good price|আগে ঘাটে পৌঁছান। আগের নৌকাই ভালো দাম পায়
First at the landing|আগে ঘাটে পৌঁছান
Sell|বেচা
Work|কাজ
Boatyard|নৌকাঘাট
Night|রাত
Nothing in the boat. The water is that way|নৌকায় কিছু নেই। পানি ওই দিকে
Nobody buys fish here|এখানে কেউ মাছ কেনে না
Hand over|দিয়ে দিন
Take it|নিন
New offers when one is taken, or next week|একটা নিলে নতুন কাজ আসে, না হলে পরের সপ্তাহে
A week goes by. Boards change, fish move, prices rest|এক সপ্তাহ কাটবে। কাজ বদলাবে, মাছ সরবে, দাম জিরোবে
What lies in the ice gets half as old as it can|বরফে রাখা মাছ অর্ধেক পুরোনো হবে
The lake opens|হ্রদ খুলবে
The lake closes|হ্রদ বন্ধ হবে
The sea opens|সাগর খুলবে
The sea closes|সাগর বন্ধ হবে
next week|পরের সপ্তাহে
Sleep here|এখানে ঘুমান
They say|লোকে বলে
Dingi|ডিঙি
Light, narrow, first to turn|হালকা, সরু, সবার আগে ঘোরে
Sampan|সাম্পান
High bow, easy in a harbour|উঁচু গলুই, ঘাটে সহজ
Beach nouka|নৌকা
Goes out through the surf|ঢেউ ভেঙে সাগরে যায়
Bara nouka|বড় নৌকা
Long, steady, a roof for the rain|লম্বা, স্থির, বৃষ্টিতে ছই আছে
Moon boat|চাঁদ নৌকা
Rides over what others go through|অন্যরা যে ঢেউ ভেদ করে, এ তার উপর দিয়ে যায়
Sea trawler|ট্রলার
Hard to stop, home in any sea|থামানো কঠিন, সব সাগরেই চলে
under you|আপনার নৌকা
in use|ব্যবহারে আছে
yours|আপনার
Take this one|এটা নিন
Paint|রং
Boats|নৌকা
Rods, nets|ছিপ, জাল
Change it|বদলান
Line on a stick. Everybody starts with it|লাঠিতে সুতা। সবাই এটা দিয়েই শুরু করে
A reel, and a tip that shows small bites|হুইল আছে, আর ডগায় ছোট টানও ধরা পড়ে
Short and stiff, for what lives under stones|খাটো আর শক্ত, পাথরের নিচের মাছের জন্য
For the fish people talk about|যে মাছের গল্প লোকে করে, তার জন্য
Rain stays off what you carry|মালপত্র বৃষ্টিতে ভেজে না
So they see you behind a wave|ঢেউয়ের আড়ালেও যেন দেখা যায়
Warm light in the rain|বৃষ্টিতে উষ্ণ আলো
So she can see where she goes|নৌকা যেন পথ দেখতে পায়
Two stations and the sea|দুটি স্টেশন আর সাগর
Sell the fish first. They do not fit in this one|আগে মাছ বেচুন। এটাতে সব ধরবে না
Not with something to deliver|পৌঁছানোর মাল থাকলে হবে না
Not while they are racing you|পাল্লার মাঝখানে হবে না
You can go at once to places you have been|যেখানে আগে গেছেন, সেখানে এখনই যেতে পারেন
Not seen yet|এখনও দেখেননি
Best price|সেরা দাম
Bring it here|এখানে আনুন
Not drawn yet|এখনও আঁকা হয়নি
The old fish|বুড়ো মাছ
The lake|হ্রদ
River mouths|মোহনা
Open sea|সাগর
Not yet|এখনও না
A fish that is nearly gone. If you meet it, it goes back|এ মাছ প্রায় হারিয়ে গেছে। পেলে ছেড়ে দিতে হয়
Somebody at a landing may know|ঘাটে কেউ হয়তো জানে
All year|সারা বছর
You let it go|আপনি ছেড়ে দিয়েছেন
First one in your book|আপনার খাতায় প্রথম
Your biggest|আপনার সবচেয়ে বড়
Landed|ধরা পড়েছে
The boat is full|নৌকা ভরে গেছে
It goes back. Nobody pays for these, and there are few left|এটা ফিরে যায়। এর দাম কেউ দেয় না, আর বাকি আছে অল্পই
Cut it free. It goes back|কেটে মুক্ত করুন। এটা ফিরে যায়
Cut it free. Slowly, it is tired|কেটে মুক্ত করুন। আস্তে, ও ক্লান্ত
Over the side|নৌকার পাশে
A boat with no engine|ইঞ্জিন ছাড়া নৌকা
A turtle in a net|জালে কচ্ছপ
A lost net|হারানো জাল
It goes on killing. Bring it in|ওটা মাছ মেরেই চলেছে। তুলে আনুন
fresh, please|তাজা চাই
Bran, mustard cake, flour. For carp|কুঁড়া, সরিষার খৈল, আটা। রুই-কাতলার জন্য
As she came|যেমন ছিল
On the prow|গলুইয়ে
Nothing|কিছু না
Flags|নিশান
All of them|সবগুলো
None|নেই
First word|প্রথম শব্দ
Second word|দ্বিতীয় শব্দ
No words|লেখা নেই
Letters|অক্ষর
English|ইংরেজি
Tins of paint wash up on quiet shores. There are eight|নির্জন পাড়ে রঙের টিন ভেসে আসে। মোট আটটি
No paint yet. Look for a tin on a quiet shore: something glints there|এখনও রং নেই। নির্জন পাড়ে খুঁজুন, কিছু একটা চকচক করে
Somebody carved this. Nobody came back for it|কেউ এটা খোদাই করেছিল। নিতে আর ফেরেনি
No carved pieces yet. They wash up on quiet shores|এখনও খোদাই কিছু নেই। নির্জন পাড়ে ভেসে আসে
Each water gives you its flag for your first job there|প্রতিটি জলে প্রথম কাজের জন্য তার নিশান পাবেন
Do one job on a water and you may fly its flag|কোনো জলে একটি কাজ করলে তার নিশান ওড়াতে পারবেন
Two words on the bow, both sides|গলুইয়ের দুই পাশে দুটি শব্দ
The same name, in Bangla or in English|একই নাম, বাংলায় বা ইংরেজিতে
The lake is lower. More of the bank is dry|হ্রদের পানি কমেছে। পাড় আরও শুকিয়েছে
The lake is coming up again|হ্রদের পানি আবার বাড়ছে
No fishing here|এখানে মাছ ধরা মানা
The river goes down to the sea|নদী সাগরের দিকে নামছে
The lake again|আবার হ্রদ
They heard you. Come up slowly|ওরা শব্দ পেয়েছে। আস্তে কাছে যান
Slow down first|আগে গতি কমান
Nothing here takes worms|এখানে কেঁচো কেউ খায় না
Nothing here takes dough|এখানে আটার টোপ কেউ খায় না
Nothing here takes small fish|এখানে ছোট মাছ কেউ খায় না
Nothing here takes a plastic fish|এখানে প্লাস্টিকের মাছ কেউ খায় না
Try worms|কেঁচো দিয়ে দেখুন
Try dough|আটার টোপ দিয়ে দেখুন
Try small fish|ছোট মাছ দিয়ে দেখুন
No fish here|এখানে মাছ নেই
Look for what floats, flies or stands in the water|দেখুন পানিতে কী ভাসে, ওড়ে বা দাঁড়িয়ে আছে
Wait. It is only looking|থামুন। ও শুধু দেখছে
It is carrying the bait away. Count to five|টোপ নিয়ে যাচ্ছে। পাঁচ পর্যন্ত গুনুন
It was only resting|ও শুধু জিরোচ্ছিল
Once more. It is tired now|আর একবার। এবার ও ক্লান্ত
It is coming up. Give line|উপরে উঠছে। সুতা ছাড়ুন
That is land|ওটা ডাঙা
Back it goes|ফিরে যাক
Back it goes. Well done|ফিরে যাক। ভালো কাজ
Only water|শুধু পানি
Some of it is bait now|কিছুটা এখন টোপ
Too shallow for a net|জালের জন্য পানি কম
Sail on. The net runs out behind you|এগিয়ে চলুন। পেছনে জাল নামছে
Too short. Try again|খুব ছোট হলো। আবার চেষ্টা করুন
The net stands. Come back in two minutes|জাল পাতা হলো। দুই মিনিট পরে ফিরুন
Hold to haul|টানতে চেপে ধরুন
Lie beside the big float first|আগে বড় ফ্লোটের পাশে যান
Your net is at the big float|আপনার জাল বড় ফ্লোটের কাছে
Too fast. It tangles|বেশি জোরে। জাল জড়িয়ে যাচ্ছে
It starts when you do|আপনি চললেই ঘড়ি চলবে
You won|আপনি জিতেছেন
Next time|পরের বার
They were first. Next time|ওরা আগে পৌঁছেছে। পরের বার
A tin box|টিনের বাক্স
A tin of paint|রঙের টিন
A carved piece|খোদাই করা কাঠ
৳ 600, and nobody knows whose|৳ ৬০০, কার কেউ জানে না
It is in the boatyard now|এখন নৌকাঘাটে আছে
The clock stops|ঘড়ি থামল
The rope holds. Slowly home|দড়ি ঠিক আছে। আস্তে ঘরে ফিরুন
It is off. Look at it go|মুক্ত। দেখুন কেমন যাচ্ছে
Lost net, 40 m of it. Take it home|হারানো জাল, ৪০ মিটার। ঘাটে নিয়ে যান
They will bring your net to the next landing|ওরা আপনার জাল পরের ঘাটে এনে দেবে
That is what they call it|লোকে ওই নামেই ডাকে
Wait for the float to go under|ফ্লোট ডোবা পর্যন্ত থামুন
Heavy. It stays down|ভারী। নিচেই থাকে
It carries the bait away. Count to five, then strike|টোপ নিয়ে যায়। পাঁচ গুনে টান দিন
Hold hard. It wants to get home|শক্ত করে ধরুন। ও ঘরে ফিরতে চায়
When it jumps, give line|লাফ দিলে সুতা ছাড়ুন
Let it run. You cannot stop it yet|ছুটতে দিন। এখন থামানো যাবে না
No strike. Lift it slowly|টান দেবেন না। আস্তে তুলুন
Too early. It had not taken it yet|বেশি আগে। তখনও টোপ নেয়নি
Too late. The bait is gone|দেরি হয়েছে। টোপ শেষ
The line broke. Let it run when the line sings|সুতা ছিঁড়ে গেছে। সুতা গান গাইলে ছুটতে দিন
The hook fell out. Keep the line tight|বড়শি খুলে গেছে। সুতা টান রাখুন
It threw the hook in the air. Give line when it jumps|লাফ দিয়ে বড়শি ফেলে দিয়েছে। লাফালে সুতা ছাড়ুন
It got home, and the line stayed there. Hold hard at the start|ঘরে ঢুকে গেছে, সুতা সেখানেই রইল। শুরুতে শক্ত করে ধরুন
Its mouth tore. Lift slower|মুখ ছিঁড়ে গেছে। আরও আস্তে তুলুন
It is off the end of the line|সুতার শেষ মাথা থেকে ছুটে গেছে
You sailed off and left the line|সুতা ফেলে নৌকা চলে গেছে
Three orders are enough|তিনটি ফরমাশই যথেষ্ট
One thing at a time|একবারে একটাই
It is getting wet|ভিজে যাচ্ছে
Something broke|কিছু একটা ভাঙল
Careful!|সাবধান!
Hold on, everybody|সবাই ধরে বসুন
It is getting late for this|এটার জন্য দেরি হয়ে যাচ্ছে
It is getting smaller already|এখনই গলতে শুরু করেছে
Keep it dry|শুকনো রাখবেন
You will smell of it for a week|এক সপ্তাহ গায়ে গন্ধ থাকবে
Long. Mind who is behind you|লম্বা। পেছনে কে আছে দেখবেন
Gently|আস্তে
Two are yours if you hurry|তাড়াতাড়ি গেলে দুটি আপনার
My sister mended these. Do not drop them|আমার বোন সেলাই করেছে। ফেলবেন না
Heavy, that is all|ভারী, এই আর কি
If it rains, put your shirt over them|বৃষ্টি হলে জামা দিয়ে ঢাকবেন
It ran yesterday|কালও চলেছে
My mother does not like waves|আমার মা ঢেউ পছন্দ করেন না
Faster, uncle|আরও জোরে, চাচা
Slowly. I am drawing|আস্তে। আমি আঁকছি
The school starts when I arrive|আমি পৌঁছালে স্কুল শুরু
Is it far? It can be far|অনেক দূর? দূর হলেও ভালো
Stop the engine before we get there|পৌঁছানোর আগে ইঞ্জিন বন্ধ করবেন
for a wedding|বিয়ের জন্য
for tonight|আজ রাতের জন্য
for the hotel|হোটেলের জন্য
for my father|আমার বাবার জন্য
for guests from the city|শহরের মেহমানদের জন্য
for the boat that leaves at five|পাঁচটার নৌকার জন্য
for the school kitchen|স্কুলের রান্নাঘরের জন্য
because he promised|কথা দেওয়া আছে
Kaptai Lake is closed|কাপ্তাই হ্রদ বন্ধ
The carp are breeding|রুই-কাতলা ডিম দিচ্ছে
The sea is closed|সাগর বন্ধ
Everything is breeding|সব মাছ ডিম দিচ্ছে
No ilish|ইলিশ ধরা মানা
The mothers are going up the rivers|মা ইলিশ নদীতে উঠছে
No young ilish|জাটকা ধরা মানা
Under 25 cm goes back|২৫ সেমির ছোট হলে ফিরে যায়
Rings on the water|পানিতে গোল ঢেউ
Hyacinth|কচুরিপানা
Dark water|কালো পানি
The old river bed|পুরোনো নদীর খাত
Birds over the water|পানির উপর পাখি
Net stakes|জালের খুঁটি
Breakers on a bar|চরে ভাঙা ঢেউ
Mouth of a creek|খালের মুখ
An old buoy|পুরোনো বয়া
Oily, smooth water|তেলতেলে স্থির পানি
Stones under you|নিচে পাথর
White around the mouth, like an old man|মুখের চারপাশ সাদা, বুড়ো মানুষের মতো
Gold on its head|মাথায় সোনালি রং
Three long scars on its back|পিঠে তিনটি লম্বা দাগ
A piece of its tail is gone|লেজের এক টুকরো নেই
Three scars, like planks|তিনটি দাগ, তক্তার মতো
It still wears somebody’s hook|মুখে এখনও কারও বড়শি
A dark ring where a net once held it|জাল যেখানে ধরেছিল, সেখানে কালো দাগ
White down one side|এক পাশ সাদা
Half of its tail is gone|লেজের অর্ধেক নেই
Its head shines under the water|পানির নিচে মাথা চকচক করে
A spoon hangs from its lip|ঠোঁটে একটা চামচ ঝুলছে
Long white scars on its back|পিঠে লম্বা সাদা দাগ
It took a hook years ago, and kept it|বহু বছর আগে বড়শি নিয়েছিল, আজও আছে
A dark ring around its body|গায়ে কালো বেড়
Its tail is cut like a moon|লেজ চাঁদের মতো কাটা
Rust and gold on its head|মাথায় মরিচা আর সোনার রং
You? It was you?|আপনি? আপনিই ধরেছেন?
My father had it on the line once. For one minute|আমার বাবার সুতায় একবার এসেছিল। এক মিনিটের জন্য
Tell it again. Slowly. From the beginning|আবার বলুন। আস্তে। শুরু থেকে
Now what will we talk about?|এখন আমরা কী নিয়ে গল্প করব?
open water|খোলা পানি
one|এক
two|দুই
three|তিন
deep holes|গভীর খাদ
the edge of the bank|পাড়ের কিনার
drowned trees|ডোবা গাছ
weed|জলজ আগাছা
the steps of a landing|ঘাটের সিঁড়ি
the river|নদী
sand bars|বালুচর
stones|পাথর
mangrove roots|ম্যানগ্রোভের শিকড়
stake nets|খুঁটিজাল
the water under birds|পাখির নিচের পানি
buoys|বয়া
the surf|ভাঙা ঢেউ
the far water|দূরের পানি
the open sea|খোলা সাগর
on the lake|হ্রদে
off Kuakata|কুয়াকাটার কাছে
between the chars|চরের মাঝে
off Cox’s Bazar|কক্সবাজারের কাছে
with dough|আটার টোপে
with a worm|কেঁচো দিয়ে
with a small fish|ছোট মাছ দিয়ে
with a plastic fish|প্লাস্টিকের মাছ দিয়ে
in the throw net|ঝাঁকি জালে
in the long net|লম্বা জালে
Only nets catch it|শুধু জালে ধরা পড়ে
Here all year|সারা বছর থাকে
The gorge|গিরিখাত
Under the bridge|সেতুর নিচে
Ice to Jibtali|জীবতলিতে বরফ
Round the point|মোড় ঘুরে
Out to the birds|পাখিদের কাছে
The channel|চ্যানেল
The long beach|লম্বা সৈকত
Nilu and her brother|নীলু আর তার ভাই
Karim mia|করিম মিয়া
The Alipur boys|আলীপুরের ছেলেরা
Two from the island|দ্বীপের দুজন
The moon boat men|চাঁদ নৌকার মাঝিরা
Trawler Shapla|ট্রলার শাপলা
Ruma|রুমা
Kamal|কামাল
Ching Pru|চিং প্রু
Jobbar|জব্বার
Shefali|শেফালী
Nayan|নয়ন
Momena|মোমেনা
Rafiq|রফিক
Suborna|সুবর্ণা
Aung|অং
Hasina|হাসিনা
Bablu|বাবলু
Mithila|মিথিলা
Sadek|সাদেক
Nilu|নীলু
Tapan|তপন
Jorina|জরিনা
Mong Sui|মং সুই
Sadhan|সাধন
Runu|রুনু
Harun|হারুন
Rahima|রহিমা
Parul|পারুল
Moti|মতি
Dilara|দিলারা
Shahjahan|শাহজাহান
Khadija|খাদিজা
Liton|লিটন
Nurjahan|নুরজাহান
Yusuf|ইউসুফ
Asma|আসমা
Bashir|বশির
Rokeya|রোকেয়া`;
for (const l of LIST.split('\n')) { const i = l.indexOf('|'); if (i > 0) { delete D[low(l.slice(0, i))]; put(l.slice(0, i), l.slice(i + 1)); } }
/** lines with a number or a name in them. $1, $2: the pieces, turned as well */
const N = '([\\d.,:]+)', FORM = [
  [`৳ ?${N}`, '৳ $1'], [`${N} kg`, '$1 কেজি'], [`${N} g`, '$1 গ্রাম'], ['kg', 'কেজি'], [`${N} km`, '$1 কিমি'], [`${N} m`, '$1 মি'], [`${N} cm`, '$1 সেমি'], [`${N} km/h`, '$1 কিমি/ঘ'], [`${N}%`, '$1%'], [`of ${N} kg`, '/ $1 কেজি'], [`of ${N}`, '/ $1'], [`${N}% good`, '$1% ভালো'], [`${N} of ${N}`, '$1/$2'], [`${N} days?`, '$1 দিন'],
  [`(January|February|March|April|May|June|July|August|September|October|November|December) ${N}`, '$2 $1'], [`${N} (January|February|March|April|May|June|July|August|September|October|November|December)`, '$1 $2'],
  ['on (\\d+ [A-Z][a-z]+)', '$1'], [`in ${N} weeks`, '$1 সপ্তাহ পরে'], [`${N} kg of (.+)`, '$1 কেজি $2'], [`${N} kg (.+)`, '$1 কেজি $2'], [`${N} of 33 places`, '৩৩টির মধ্যে $1টি জায়গা'], [`${N} of 21 things found`, '২১টির মধ্যে $1টি জিনিস পেয়েছেন'],
  ['Tie up at (.+)', '$1 ঘাটে ভিড়ুন'], ['No fishing until (.+)', '$1 পর্যন্ত মাছ ধরা বন্ধ'], ['No ilish until (.+)', '$1 পর্যন্ত ইলিশ ধরা মানা'], ['Closed until (.+)', '$1 পর্যন্ত বন্ধ'], [`Rain in ${N} min`, '$1 মিনিটে বৃষ্টি'], [`Out of the rain in ${N} min`, '$1 মিনিটে বৃষ্টির বাইরে'], [`Dry in ${N} min`, '$1 মিনিটে শুকনো'],
  ['Sell all (.+)', 'সব বেচুন $1'], ['Buy (.+)', 'কিনুন $1'], [`holds ${N} kg`, '$1 কেজি সয়'], [`${N} m wide`, '$1 মি চওড়া'], [`fresh ${N} min`, '$1 মিনিট তাজা'], [`${N} ৳ short`, '৳ $1 কম আছে'], [`Going now ages the fish by ${N} minutes?`, 'এখনই গেলে মাছ $1 মিনিট পুরোনো হবে'],
  ['For (.+)', '$1-এর জন্য'], ['(.+) waits', '$1 অপেক্ষায়'], ['(.+) is waiting for this', '$1 এটার অপেক্ষায় আছেন'], ['(.+) asked for one of these', '$1 এমন একটি চেয়েছেন'], ['That is what (.+) asked for', '$1 এটাই চেয়েছেন'], ['Best (.+)', 'সেরা $1'], ['You (.+)', 'আপনি $1'], ['They (.+)', 'ওরা $1'], ['(.+) is a sanctuary', '$1 অভয়াশ্রম'],
  ['About (৳.+) at a good landing', 'ভালো ঘাটে প্রায় $1'], [`${N} cm is the least you may keep`, 'রাখতে হলে অন্তত $1 সেমি হতে হবে'], ['Too small', 'খুব ছোট'], [`${N} cm is the least`, 'অন্তত $1 সেমি চাই'], ['The net is in', 'জাল উঠেছে'], [`${N} kg aboard`, 'নৌকায় $1 কেজি'], [`Fish book / ${N} of 39`, 'মাছের খাতা / ৩৯টির মধ্যে $1টি'], [`Over the side / ${N} of ${N}`, 'নৌকার পাশে / $1/$2'],
  [`Gold is ${N}`, 'সোনা $1'], [`bronze ${N}`, 'ব্রোঞ্জ $1'], [`(Gold|Silver|Bronze) ${N}`, '$1 $2'], [`(Gold|Silver|Bronze) is ${N}`, '$1 $2'], ['Your best: (.+)', 'আপনার সেরা: $1'], [`Your best is ${N}`, 'আপনার সেরা $1'], ['Your best yet', 'এ পর্যন্ত আপনার সেরা'], ['(৳.+) from the people on the jetty', 'জেটির লোকেরা দিল $1'], ['(.+): ([\\d.]+ kg)', '$1: $2'], [`(.+) had ${N} kg`, '$1 পেয়েছে $2 কেজি'], ['First at (.+) gets the good price', 'আগে $1 পৌঁছালে ভালো দাম'],
  [`(.+) out`, '$1 দূরে'], ['Bring her here on a rope', 'দড়ি বেঁধে এখানে আনুন'], ['To (.+)', 'গন্তব্য $1'], ['A (.+) nobody has landed', '$1, আজও কেউ তুলতে পারেনি'], ['Somebody lost a rod near (.+)', '$1-এর কাছে একজনের ছিপ টেনে নিয়ে গেছে'], ['They saw it', 'লোকে দেখেছে'], [`(.+), ${N} m from (.+)`, '$1, $3 থেকে $2 মিটার'], ['It is on your map now', 'এখন আপনার মানচিত্রে আছে'],
  ['near (.+)', '$1-এর কাছে'], ['Catch (one|two|three) more, and you know what it likes', 'আরও $1টি ধরুন, তাহলে জানবেন ও কী পছন্দ করে'], ['Likes (.+?) and (.+)', 'থাকে: $1, $2'], ['Likes (.+)', 'থাকে: $1'], ['Takes (.+), (.+) or (.+)', 'টোপ: $1, $2 বা $3'], ['Takes (.+) or (.+)', 'টোপ: $1 বা $2'], ['Takes (.+)', 'টোপ: $1'], ['Best from (.+) to (.+)', '$1 থেকে $2 সবচেয়ে ভালো'], ['the (.+)', '$1'],
  [`${N} (.+)`, '$1টি $2'],
].map(([a, b]) => [new RegExp('^' + a + '$', 'i'), b]);
const KEY = /^([A-Z]|Space|Esc|Back|LB|RB|LT|RT|Tab|← →|↓|↑|tanziro\.com|\+|–|-)$/, latin = /[A-Za-z]/, bangla = /[\u0980-\u09ff]/, seen = new Map();
const part = (s, by, join, deep) => { const L = s.split(by); if (L.length < 2) return null; const Q = L.map((q) => go(q, deep + 1)); return Q.every((q) => q != null) ? Q.join(join) : null; };
/** several sentences in one line. Two that belong together are known as one, so the longest piece is tried first */
const lines = (s, deep) => { const L = s.split(/(?<=[.?!]) /); if (L.length < 2) return null; const Q = []; for (let i = 0; i < L.length;) { let n = L.length - i, q = null; for (; n > 0 && q == null; n--) if (n < L.length) q = n === 1 ? go(L[i], deep + 1) : low(L.slice(i, i + n).join(' ')) in D ? go(L.slice(i, i + n).join(' '), deep + 1) : null; if (q == null) return null; Q.push(q); i += n + 1; } return Q.join(' '); };
function go(s, deep = 0) { s = s.trim(); if (!latin.test(s)) return digits(s); if (deep > 6) return null; const k = low(s); if (k in D) return D[k] + (/[^.]\.$/.test(s) ? '।' : ''); if (KEY.test(s)) return s;
  let q = part(s, /\s+\/\s+/, '  /  ', deep) ?? part(s, /\s+·\s+/, '  ·  ', deep) ?? lines(s, deep); if (q != null) return q; const dot = /\.$/.test(s), body = s.replace(/\.$/, '').replace(/\s+/g, ' ');
  for (const [re, to] of FORM) { const m = re.exec(body); if (!m || !/^\^(Takes|\(\.\+\), )/.test(re.source) && m.slice(1).some((v) => /, /.test(v))) continue; const P = m.slice(1).map((v) => go(v, deep + 1)); if (P.some((v) => v == null)) continue; return to.replace(/\$(\d)/g, (_, i) => P[i - 1]) + (dot ? '।' : ''); }
  q = part(body, /, /, ', ', deep); return q == null ? null : q + (dot && !/[।?!]$/.test(q) ? '।' : ''); }
/** the Bangla of a line, or the line itself when it is not known */
export function tr(s) { if (!LANG.bn || typeof s !== 'string') return s; let q = seen.get(s); if (q === undefined) { q = go(s) ?? s; if (seen.size > 4000) seen.clear(); seen.set(s, q); if (LANG.miss && q === s && latin.test(s) && !KEY.test(s)) LANG.miss.add(s); } return q; }
let pen; const wide = (s, size, w, face) => { try { pen ||= document.createElement('canvas').getContext('2d'); pen.font = `${w} ${size}px ${face}`; return pen.measureText(s).width; } catch { return s.length*size*.45; } };
/** a text of kit.js as it goes on the page. The small Bangla line under a name becomes the English one, so both stay there. A line that would run too long is set smaller */
export function turn(it) { if (!LANG.bn) return it; if (it.f === 'bn') { const e = E[it.s]; return e ? { ...it, s: e, f: 'num' } : it; } const s = tr(it.s); if (!bangla.test(s)) return it; if (it.s === s) return { ...it, f: 'both', ls: 0 };
  const was = wide(it.s, it.size, it.w, it.f === 'body' || it.f === 'mix2' ? 'Barlow' : '"Barlow Condensed"')*(1 + (it.ls || 0)*2), is = wide(s, it.size, it.w, '"Anek Bangla"'), num = !latin.test(it.s), room = it.fit || (num ? was : Math.max(was*1.12 + 8, it.size*3)); return { ...it, s, f: 'both', ls: 0, size: +(it.size*Math.max(num ? .6 : .72, Math.min(1, room/Math.max(1, is)))).toFixed(1), y: it.y }; }
