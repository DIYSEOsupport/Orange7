```html
<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>SEVEN Sports Bar & Grille | Port Charlotte, FL</title>
    
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    
    <!-- Google Fonts: Oswald & Roboto Condensed -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&family=Roboto+Condensed:ital,wght@0,300;0,400;0,700;1,400&display=swap" rel="stylesheet">
    
    <!-- FontAwesome Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        brand: {
                            black: '#0A0A0A',
                            dark: '#121212',
                            card: '#181818',
                            orange: '#FF6B00',
                            orangeHover: '#E05D00',
                            orangeGlow: 'rgba(255, 107, 0, 0.35)',
                            red: '#CC1F2D',
                            gold: '#FFB800'
                        }
                    },
                    fontFamily: {
                        oswald: ['Oswald', 'sans-serif'],
                        roboto: ['Roboto Condensed', 'sans-serif']
                    },
                    boxShadow: {
                        'glow-orange': '0 0 20px rgba(255, 107, 0, 0.4)',
                        'glow-red': '0 0 20px rgba(204, 31, 45, 0.4)',
                        'glass': '0 8px 32px 0 rgba(0, 0, 0, 0.8)'
                    }
                }
            }
        }
    </script>

    <style>
        /* Custom Skew & Broadcast Stylings */
        body {
            background-color: #0A0A0A;
            color: #FFFFFF;
            font-family: 'Roboto Condensed', sans-serif;
            overflow-x: hidden;
            user-select: none;
            -webkit-tap-highlight-color: transparent;
        }

        h1, h2, h3, h4, .font-heading {
            font-family: 'Oswald', sans-serif;
            text-transform: uppercase;
        }

        /* Skewed UI Container Helper */
        .skew-tag {
            transform: skewX(-12deg);
        }
        .skew-tag-inner {
            transform: skewX(12deg);
        }

        /* Glass Card Effect */
        .glass-card {
            background: rgba(20, 20, 20, 0.85);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 107, 0, 0.2);
        }

        .glass-card-hover:hover {
            border-color: rgba(255, 107, 0, 0.7);
            box-shadow: 0 0 20px rgba(255, 107, 0, 0.3);
        }

        /* Live Broadcast Ticker Animation */
        @keyframes ticker {
            0% { transform: translate3d(0, 0, 0); }
            100% { transform: translate3d(-50%, 0, 0); }
        }
        .ticker-wrap {
            width: 100%;
            overflow: hidden;
            white-space: nowrap;
        }
        .ticker-move {
            display: inline-block;
            white-space: nowrap;
            animation: ticker 25s linear infinite;
        }

        /* Canvas background overlay */
        #sizzleCanvas {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            pointer-events: none;
            z-index: 1;
        }

        /* Custom Scrollbar */
        ::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        ::-webkit-scrollbar-track {
            background: #0A0A0A;
        }
        ::-webkit-scrollbar-thumb {
            background: #FF6B00;
            border-radius: 3px;
        }

        /* Pulse glowing animation */
        @keyframes pulseGlow {
            0%, 100% { opacity: 0.8; filter: drop-shadow(0 0 5px #FF6B00); }
            50% { opacity: 1; filter: drop-shadow(0 0 15px #FF6B00); }
        }
        .animate-glow {
            animation: pulseGlow 2s infinite ease-in-out;
        }
    </style>
</head>
<body class="relative min-h-screen pb-24 md:pb-12 text-gray-100">

    <!-- Ember & Grill Canvas Layer -->
    <canvas id="sizzleCanvas"></canvas>

    <!-- TOP BROADCAST SCOREBUG / TICKER HEADER -->
    <header class="sticky top-0 z-50 bg-black/95 border-b border-brand-orange/40 shadow-lg backdrop-blur-md">
        <!-- Live Alert Ticker -->
        <div class="bg-gradient-to-r from-brand-red via-brand-orange to-brand-red text-black font-bold text-xs uppercase tracking-wider py-1 border-b border-black/50 overflow-hidden relative z-10 flex items-center">
            <div class="bg-black text-brand-orange px-3 py-0.5 font-heading text-sm skew-tag ml-2 flex items-center gap-1.5 z-20 shrink-0">
                <span class="w-2 h-2 rounded-full bg-brand-red animate-ping inline-block"></span>
                <span class="skew-tag-inner font-extrabold tracking-widest">LIVE BROADCAST</span>
            </div>
            <div class="ticker-wrap pl-4">
                <div class="ticker-move text-white font-medium tracking-wide">
                    🔥 10 HD SCREENS WITH FULL AUDIO • TONIGHT: UFC FIGHT NIGHT & HAPPY HOUR $4 DRAFTS 4PM-7PM • TEXT "SEVEN" TO 555-0199 FOR 10% OFF YOUR FIRST ORDER • HOME OF PORT CHARLOTTE'S BIGGEST SMASH BURGER & SMOKED WINGS • &nbsp;
                </div>
            </div>
        </div>

        <!-- Main Nav Header -->
        <div class="max-w-7xl mx-auto px-4 py-3 flex items-center justify-between">
            <!-- Brand Logo -->
            <div class="flex items-center space-x-3 cursor-pointer" onclick="navigateTo('hero')">
                <div class="bg-brand-orange text-black font-heading text-3xl font-extrabold px-3 py-1 skew-tag shadow-glow-orange flex items-center justify-center">
                    <span class="skew-tag-inner tracking-tighter">SEVEN</span>
                </div>
                <div>
                    <div class="font-heading font-extrabold text-xl tracking-wider text-white leading-none">
                        SPORTS BAR <span class="text-brand-orange">&</span> GRILLE
                    </div>
                    <div class="text-xs text-gray-400 tracking-widest font-roboto uppercase">
                        PORT CHARLOTTE, FL • EST. 2024
                    </div>
                </div>
            </div>

            <!-- Sound & Sizzle Toggle Button -->
            <div class="flex items-center space-x-3">
                <button id="sizzleAudioBtn" onclick="toggleSizzleAudio()" class="hidden md:flex items-center gap-2 bg-brand-dark hover:bg-black border border-brand-orange/50 text-brand-orange px-3 py-1.5 rounded-none skew-tag transition-all text-sm font-heading">
                    <span class="skew-tag-inner flex items-center gap-2">
                        <i id="audioIcon" class="fa-solid fa-volume-xmark text-brand-orange"></i>
                        <span id="audioText">GRILL SIZZLE [OFF]</span>
                    </span>
                </button>

                <!-- Admin Mode Toggle Switch -->
                <button onclick="toggleAdminMode()" id="adminToggleBtn" class="bg-zinc-800 hover:bg-zinc-700 text-xs text-gray-300 border border-zinc-600 px-2.5 py-1.5 skew-tag transition-all">
                    <span class="skew-tag-inner flex items-center gap-1.5">
                        <i class="fa-solid fa-sliders text-brand-orange"></i>
                        <span id="adminBtnText">MANAGER EDIT</span>
                    </span>
                </button>

                <!-- Cart Icon Button -->
                <button onclick="openCartModal()" class="relative bg-brand-orange hover:bg-brand-orangeHover text-black p-2 px-3 font-heading text-lg font-bold skew-tag shadow-glow-orange transition-all">
                    <div class="skew-tag-inner flex items-center gap-1">
                        <i class="fa-solid fa-beer-mug-empty text-xl"></i>
                        <span id="cartCount" class="bg-black text-brand-orange text-xs px-1.5 py-0.5 font-bold rounded-full ml-1">0</span>
                    </div>
                </button>
            </div>
        </div>

        <!-- Navigation Tabs (Skewed) -->
        <nav class="bg-black/90 border-t border-zinc-800/80 px-2 overflow-x-auto scrollbar-none">
            <div class="max-w-7xl mx-auto flex space-x-1 sm:space-x-2 py-1.5">
                <button onclick="navigateTo('menu')" id="nav-menu" class="nav-tab px-4 py-1.5 text-sm font-heading font-bold skew-tag bg-brand-orange text-black">
                    <span class="skew-tag-inner"><i class="fa-solid fa-utensils mr-1.5"></i>GAME DAY MENU</span>
                </button>
                <button onclick="navigateTo('events')" id="nav-events" class="nav-tab px-4 py-1.5 text-sm font-heading font-bold skew-tag bg-zinc-800 text-gray-300 hover:text-white hover:bg-zinc-700">
                    <span class="skew-tag-inner"><i class="fa-solid fa-trophy mr-1.5"></i>EVENTS & SCHEDULE</span>
                </button>
                <button onclick="navigateTo('rewards')" id="nav-rewards" class="nav-tab px-4 py-1.5 text-sm font-heading font-bold skew-tag bg-zinc-800 text-gray-300 hover:text-white hover:bg-zinc-700">
                    <span class="skew-tag-inner"><i class="fa-solid fa-star mr-1.5"></i>VIP REWARDS</span>
                </button>
                <button onclick="navigateTo('alerts')" id="nav-alerts" class="nav-tab px-4 py-1.5 text-sm font-heading font-bold skew-tag bg-zinc-800 text-gray-300 hover:text-white hover:bg-zinc-700">
                    <span class="skew-tag-inner"><i class="fa-solid fa-bullhorn mr-1.5"></i>PROMO ALERTS</span>
                </button>
                <button onclick="openReservationModal()" class="px-4 py-1.5 text-sm font-heading font-bold skew-tag bg-brand-red text-white hover:bg-red-700 ml-auto">
                    <span class="skew-tag-inner"><i class="fa-solid fa-chair mr-1.5"></i>RESERVE TABLE</span>
                </button>
            </div>
        </nav>
    </header>

    <!-- MAIN CONTENT CONTAINER -->
    <main class="relative z-10 max-w-7xl mx-auto px-4 pt-6 space-y-12">

        <!-- HERO BANNER -->
        <section id="heroSection" class="relative overflow-hidden rounded-none border border-brand-orange/40 bg-gradient-to-br from-zinc-950 via-zinc-900 to-black p-6 md:p-10 shadow-2xl">
            <div class="absolute -right-12 -bottom-12 opacity-15 pointer-events-none text-brand-orange">
                <i class="fa-solid fa-football text-[260px]"></i>
            </div>

            <div class="relative z-10 max-w-3xl space-y-4">
                <div class="inline-flex items-center gap-2 bg-brand-orange/20 border border-brand-orange text-brand-orange text-xs px-3 py-1 font-heading uppercase tracking-widest skew-tag">
                    <span class="skew-tag-inner font-bold"><i class="fa-solid fa-fire mr-1"></i> HIGH ENERGY SPORTS & SMOKED BBQ</span>
                </div>
                
                <h1 class="text-4xl sm:text-6xl font-extrabold tracking-tight text-white leading-none">
                    PORT CHARLOTTE'S <br>
                    <span class="text-transparent bg-clip-text bg-gradient-to-r from-brand-orange via-amber-400 to-brand-orange animate-glow">HARDCORE GAME DAY</span> <br>
                    HEADQUARTERS
                </h1>

                <p class="text-gray-300 text-lg md:text-xl font-light max-w-2xl">
                    10 Giant HD Screens. House-Smoked Wings. Cold Draft Beer. Pure aggressive sports energy with no shortcuts.
                </p>

                <div class="pt-2 flex flex-wrap gap-3">
                    <button onclick="navigateTo('menu')" class="bg-brand-orange hover:bg-brand-orangeHover text-black font-heading font-extrabold text-lg px-6 py-3 skew-tag shadow-glow-orange transition-all flex items-center gap-2">
                        <span class="skew-tag-inner"><i class="fa-solid fa-fire-burner mr-2"></i>EXPLORE THE MENU</span>
                    </button>
                    <button onclick="toggleSizzleAudio()" class="md:hidden bg-zinc-800 border border-brand-orange/50 text-brand-orange font-heading text-lg px-4 py-3 skew-tag">
                        <span class="skew-tag-inner"><i class="fa-solid fa-volume-high mr-2"></i>BBQ SOUND FX</span>
                    </button>
                    <button onclick="openSpinWheelModal()" class="bg-gradient-to-r from-brand-red to-rose-700 text-white font-heading font-extrabold text-lg px-6 py-3 skew-tag shadow-glow-red transition-all flex items-center gap-2">
                        <span class="skew-tag-inner"><i class="fa-solid fa-dice mr-2"></i>SPIN TO WIN PERK</span>
                    </button>
                </div>
            </div>

            <!-- Quick Game Day Stats Scoreboard -->
            <div class="mt-8 grid grid-cols-2 sm:grid-cols-4 gap-3 pt-6 border-t border-zinc-800">
                <div class="bg-black/60 p-3 border-l-2 border-brand-orange">
                    <div class="text-xs text-gray-400 font-heading">SCREENS ON</div>
                    <div class="text-2xl font-heading font-bold text-white">10 HD 4K TVS</div>
                </div>
                <div class="bg-black/60 p-3 border-l-2 border-brand-orange">
                    <div class="text-xs text-gray-400 font-heading">SIGNATURE SAUCES</div>
                    <div class="text-2xl font-heading font-bold text-white">7 CRAFT SAUCES</div>
                </div>
                <div class="bg-black/60 p-3 border-l-2 border-brand-orange">
                    <div class="text-xs text-gray-400 font-heading">HAPPY HOUR</div>
                    <div class="text-2xl font-heading font-bold text-brand-orange">4PM - 7PM DAILY</div>
                </div>
                <div class="bg-black/60 p-3 border-l-2 border-brand-orange">
                    <div class="text-xs text-gray-400 font-heading">LOCATION</div>
                    <div class="text-sm font-heading font-bold text-white">1100 EL JOBEAN RD</div>
                </div>
            </div>
        </section>

        <!-- MODULE 1: GAME DAY MENU & INSTANT PRICE MANAGER -->
        <section id="menuModule" class="space-y-6">
            <div class="flex flex-col md:flex-row md:items-end justify-between gap-4 border-b border-zinc-800 pb-4">
                <div>
                    <div class="text-brand-orange font-heading font-bold text-sm tracking-widest uppercase flex items-center gap-2">
                        <span class="w-2 h-2 bg-brand-orange inline-block"></span>
                        TASK 1: INSTANT MENU SYSTEM
                    </div>
                    <h2 class="text-3xl md:text-4xl font-extrabold text-white tracking-tight">
                        THE SEVEN <span class="text-brand-orange">POWER MENU</span>
                    </h2>
                </div>

                <!-- Admin Editor Alert Indicator -->
                <div id="adminBanner" class="hidden bg-amber-500/10 border border-amber-500/50 p-2.5 px-4 text-amber-400 text-sm flex items-center gap-3">
                    <i class="fa-solid fa-pen-to-square text-lg animate-bounce"></i>
                    <div>
                        <span class="font-bold">MANAGER EDIT MODE ACTIVE:</span> Click on prices or titles directly below to modify live menu items instantly!
                    </div>
                </div>

                <!-- Search & Filters -->
                <div class="flex flex-wrap items-center gap-2">
                    <div class="relative min-w-[200px]">
                        <input type="text" id="menuSearchInput" oninput="filterMenu()" placeholder="Search wings, burgers..." class="w-full bg-zinc-900 border border-zinc-700 text-white text-sm px-3 py-2 pl-9 focus:outline-none focus:border-brand-orange">
                        <i class="fa-solid fa-magnifying-glass absolute left-3 top-2.5 text-gray-500 text-sm"></i>
                    </div>
                    <button onclick="filterSpicyOnly()" id="spicyBtn" class="bg-zinc-900 border border-zinc-700 text-gray-300 hover:text-white px-3 py-2 text-xs font-heading flex items-center gap-1">
                        <i class="fa-solid fa-pepper-hot text-brand-red"></i> SPICY ONLY
                    </button>
                </div>
            </div>

            <!-- Category Pills -->
            <div id="categoryContainer" class="flex items-center gap-2 overflow-x-auto pb-2 scrollbar-none">
                <!-- Injected via JS -->
            </div>

            <!-- Menu Grid -->
            <div id="menuGrid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                <!-- Menu items injected dynamically -->
            </div>
        </section>

        <!-- MODULE 2: EVENTS & SCHEDULE MODULE -->
        <section id="eventsModule" class="space-y-6 pt-6">
            <div class="border-b border-zinc-800 pb-4 flex flex-col md:flex-row md:items-end justify-between gap-4">
                <div>
                    <div class="text-brand-orange font-heading font-bold text-sm tracking-widest uppercase flex items-center gap-2">
                        <span class="w-2 h-2 bg-brand-orange inline-block"></span>
                        TASK 2: EVENTS & GAME DAY HUB
                    </div>
                    <h2 class="text-3xl md:text-4xl font-extrabold text-white tracking-tight">
                        LIVE SPORTS <span class="text-brand-orange">& GAME DAY SCHEDULE</span>
                    </h2>
                </div>

                <!-- Countdown Banner -->
                <div class="bg-zinc-900 border border-brand-orange/40 p-3 skew-tag flex items-center gap-4">
                    <div class="skew-tag-inner flex items-center gap-3">
                        <div class="text-right">
                            <div class="text-[10px] text-gray-400 font-heading tracking-widest">NEXT MARQUEE EVENT</div>
                            <div id="nextEventName" class="text-sm font-bold text-brand-orange">UFC 305: MAIN CARD BROADCAST</div>
                        </div>
                        <div id="countdownBox" class="bg-black px-3 py-1 font-heading text-lg font-bold text-white tracking-wider border border-zinc-700">
                            02d : 14h : 35m
                        </div>
                    </div>
                </div>
            </div>

            <!-- Events List Grid -->
            <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <!-- Main Featured Broadcast -->
                <div class="lg:col-span-2 glass-card p-6 border-l-4 border-brand-orange relative overflow-hidden space-y-4">
                    <div class="flex items-center justify-between">
                        <span class="bg-brand-red text-white text-xs font-heading font-bold px-3 py-1 tracking-widest skew-tag">
                            <span class="skew-tag-inner">MAIN EVENT BROADCAST</span>
                        </span>
                        <span class="text-gray-400 text-xs font-roboto"><i class="fa-solid fa-clock mr-1 text-brand-orange"></i> THIS SATURDAY @ 8:00 PM</span>
                    </div>

                    <h3 class="text-3xl font-extrabold text-white tracking-wide">
                         Tampa Bay Bucs vs. Atlanta Falcons <br>
                        <span class="text-brand-orange font-normal text-xl">SUNDAY FOOTBALL TAKEOVER</span>
                    </h3>

                    <p class="text-gray-300 text-sm leading-relaxed">
                        Catch all the action with stadium audio turned UP! Specials include $1 Smoked Wings during all game drives, $15 Domestic Draft Buckets, and $5 Tailgate Shots.
                    </p>

                    <div class="grid grid-cols-3 gap-2 pt-2">
                        <div class="bg-black/60 p-2.5 text-center border border-zinc-800">
                            <div class="text-[10px] text-gray-400">AUDIO</div>
                            <div class="text-xs font-heading font-bold text-white">STADIUM STEREO SOUND</div>
                        </div>
                        <div class="bg-black/60 p-2.5 text-center border border-zinc-800">
                            <div class="text-[10px] text-gray-400">FEATURED SPECIAL</div>
                            <div class="text-xs font-heading font-bold text-brand-orange">$1 WINGS / DRIVE</div>
                        </div>
                        <div class="bg-black/60 p-2.5 text-center border border-zinc-800">
                            <div class="text-[10px] text-gray-400">TABLE STATUS</div>
                            <div class="text-xs font-heading font-bold text-amber-400">7 SEATS REMAINING</div>
                        </div>
                    </div>

                    <div class="pt-2 flex items-center justify-between">
                        <button onclick="openReservationModal('Bucs vs Falcons Game Day')" class="bg-brand-orange hover:bg-brand-orangeHover text-black font-heading font-bold text-sm px-5 py-2.5 skew-tag">
                            <span class="skew-tag-inner"><i class="fa-solid fa-chair mr-2"></i>LOCK IN A TABLE</span>
                        </button>
                        <span class="text-xs text-gray-400 italic">No cover charge • First come / Reserved booths</span>
                    </div>
                </div>

                <!-- Upcoming Schedule List -->
                <div class="glass-card p-5 space-y-4">
                    <h4 class="font-heading text-xl font-bold text-white border-b border-zinc-800 pb-2 flex items-center justify-between">
                        <span>THIS WEEK'S LINEUP</span>
                        <i class="fa-solid fa-calendar-days text-brand-orange"></i>
                    </h4>

                    <div id="eventsList" class="space-y-3">
                        <!-- Events JS rendered -->
                    </div>
                </div>
            </div>
        </section>

        <!-- MODULE 3: VIP REWARDS & FAN CLUB -->
        <section id="rewardsModule" class="space-y-6 pt-6">
            <div class="border-b border-zinc-800 pb-4">
                <div class="text-brand-orange font-heading font-bold text-sm tracking-widest uppercase flex items-center gap-2">
                    <span class="w-2 h-2 bg-brand-orange inline-block"></span>
                    TASK 2: REWARDS MODULE
                </div>
                <h2 class="text-3xl md:text-4xl font-extrabold text-white tracking-tight">
                    SEVEN <span class="text-brand-orange">VIP FAN CLUB</span>
                </h2>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <!-- Virtual VIP Membership Card -->
                <div class="bg-gradient-to-br from-zinc-900 via-black to-zinc-900 border border-brand-orange/60 p-6 relative overflow-hidden shadow-2xl skew-tag">
                    <div class="skew-tag-inner space-y-6">
                        <div class="flex items-center justify-between">
                            <div class="font-heading font-extrabold text-2xl tracking-wider text-white">
                                SEVEN <span class="text-brand-orange">MVP PASS</span>
                            </div>
                            <span class="bg-brand-orange text-black font-heading font-bold text-xs px-2.5 py-1 uppercase">HALL OF FAME TIER</span>
                        </div>

                        <div class="space-y-1">
                            <div class="text-xs text-gray-400 font-roboto">MEMBER NAME</div>
                            <div id="vipMemberName" class="font-heading text-2xl font-bold text-white tracking-wide">MIKE "THE TANK" JOHNSON</div>
                            <div class="text-xs text-brand-orange font-mono">ID: #777-PC-GRILL</div>
                        </div>

                        <!-- Points Progress Bar -->
                        <div class="space-y-2">
                            <div class="flex justify-between text-xs font-heading">
                                <span class="text-gray-300">CURRENT POINTS: <strong class="text-brand-orange" id="userPointsVal">850 PTS</strong></span>
                                <span class="text-gray-400">NEXT TIER: 1000 PTS (FREE WING BUCKET)</span>
                            </div>
                            <div class="w-full bg-zinc-800 h-3 border border-zinc-700 p-0.5">
                                <div id="progressBarInner" class="bg-gradient-to-r from-amber-500 to-brand-orange h-full" style="width: 85%;"></div>
                            </div>
                        </div>

                        <!-- VIP Perks Quick Icons -->
                        <div class="grid grid-cols-3 gap-2 text-center pt-2">
                            <div class="bg-zinc-900/80 p-2 border border-zinc-800">
                                <i class="fa-solid fa-beer-mug-empty text-brand-orange text-lg"></i>
                                <div class="text-[10px] font-heading text-gray-300 mt-1">FREE DRAFT @ 500</div>
                            </div>
                            <div class="bg-zinc-900/80 p-2 border border-zinc-800">
                                <i class="fa-solid fa-drumstick-bite text-brand-orange text-lg"></i>
                                <div class="text-[10px] font-heading text-gray-300 mt-1">FREE WINGS @ 1000</div>
                            </div>
                            <div class="bg-zinc-900/80 p-2 border border-zinc-800">
                                <i class="fa-solid fa-crown text-brand-orange text-lg"></i>
                                <div class="text-[10px] font-heading text-gray-300 mt-1">BOOTH PRIORITY</div>
                            </div>
                        </div>

                        <!-- Digital QR Pass Code Button -->
                        <button onclick="showQRCodeModal()" class="w-full bg-zinc-800 hover:bg-zinc-700 text-white font-heading text-sm py-2 border border-zinc-600 flex items-center justify-center gap-2">
                            <i class="fa-solid fa-qrcode text-brand-orange"></i> DISPLAY DIGITAL SCANNER PASS
                        </button>
                    </div>
                </div>

                <!-- Interactive Reward Scratch & Wheel Perk Generator -->
                <div class="lg:col-span-2 glass-card p-6 space-y-4 border-l-4 border-brand-red">
                    <div class="flex items-center justify-between border-b border-zinc-800 pb-3">
                        <h3 class="font-heading text-2xl font-bold text-white">
                            DAILY GAME DAY <span class="text-brand-orange">SPIN & PERK GENERATOR</span>
                        </h3>
                        <span class="bg-brand-red text-white text-xs font-bold px-2 py-0.5">1 SPIN / DAY</span>
                    </div>

                    <p class="text-gray-300 text-sm">
                        As a Seven VIP Fan Club member, test your luck before heading to 1100 El Jobean Rd! Win instant drink upgrades, free appetizer tokens, or bonus rewards points.
                    </p>

                    <!-- Interactive Wheel/Scratch Display Box -->
                    <div class="bg-black/80 border border-zinc-800 p-6 text-center space-y-4">
                        <div id="rewardBoxDisplay" class="py-6 space-y-2">
                            <div class="text-4xl text-brand-orange"><i class="fa-solid fa-gift animate-bounce"></i></div>
                            <div class="font-heading text-2xl font-bold text-white">YOUR DAILY REWARD IS READY!</div>
                            <div class="text-xs text-gray-400">Tap below to spin the Seven Game Day Wheel</div>
                        </div>

                        <div class="flex justify-center gap-3">
                            <button id="spinBtn" onclick="triggerRewardSpin()" class="bg-brand-orange hover:bg-brand-orangeHover text-black font-heading font-extrabold text-lg px-8 py-3 skew-tag shadow-glow-orange">
                                <span class="skew-tag-inner"><i class="fa-solid fa-rotate-right mr-2"></i>SPIN REWARD WHEEL</span>
                            </button>
                            <button onclick="addBonusPoints(50)" class="bg-zinc-800 text-gray-300 hover:text-white font-heading text-sm px-4 py-3 border border-zinc-700">
                                +50 CHECK-IN PTS
                            </button>
                        </div>
                    </div>

                    <!-- Claimed Perks Wallet -->
                    <div>
                        <div class="text-xs font-heading text-gray-400 uppercase tracking-widest mb-2">ACTIVE UNCLAIMED PERKS</div>
                        <div id="claimedPerksList" class="space-y-2">
                            <div class="bg-zinc-900 p-3 border-l-2 border-amber-500 flex items-center justify-between text-sm">
                                <div>
                                    <span class="font-bold text-white">$5 OFF ANY BURGER BUCKET</span>
                                    <div class="text-xs text-gray-400">Valid today only at Seven Sports Bar & Grille</div>
                                </div>
                                <button onclick="usePerk(this)" class="bg-amber-500 text-black font-heading font-bold text-xs px-3 py-1">REDEEM</button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- MODULE 4: PROMO ALERTS SYSTEM -->
        <section id="alertsModule" class="space-y-6 pt-6">
            <div class="border-b border-zinc-800 pb-4">
                <div class="text-brand-orange font-heading font-bold text-sm tracking-widest uppercase flex items-center gap-2">
                    <span class="w-2 h-2 bg-brand-orange inline-block"></span>
                    TASK 3: BROADCAST PROMO ALERTS & COPY VAULT
                </div>
                <h2 class="text-3xl md:text-4xl font-extrabold text-white tracking-tight">
                    HIGH-OCTANE <span class="text-brand-orange">PROMO ALERTS ENGINE</span>
                </h2>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <!-- Alert Broadcast Simulator -->
                <div class="glass-card p-6 space-y-4 border-l-4 border-brand-orange">
                    <h3 class="font-heading text-2xl font-bold text-white flex items-center justify-between">
                        <span>SIMULATE LIVE PUSH</span>
                        <i class="fa-solid fa-tower-cell text-brand-orange"></i>
                    </h3>

                    <p class="text-xs text-gray-300">
                        Test how Seven's aggressive, sports-broadcast voice alerts render on customer mobile screens in real-time.
                    </p>

                    <div class="space-y-3">
                        <div>
                            <label class="block text-xs font-heading text-gray-400 mb-1">SELECT PROMO CAMPAIGN TYPE</label>
                            <select id="promoPresetSelect" onchange="loadPresetPromo()" class="w-full bg-zinc-900 border border-zinc-700 text-white text-sm p-2 focus:outline-none focus:border-brand-orange">
                                <option value="nfl">🏈 NFL Sunday Game Day Blast</option>
                                <option value="ufc">💥 UFC Fight Night Main Event</option>
                                <option value="trivia">🧠 Trivia & Smash Burger Tuesday</option>
                                <option value="happyhour">🍺 Heavy Hitter Happy Hour Rush</option>
                            </select>
                        </div>

                        <div>
                            <label class="block text-xs font-heading text-gray-400 mb-1">ALERT HEADLINE</label>
                            <input type="text" id="alertHeadlineInput" class="w-full bg-zinc-900 border border-zinc-700 text-white text-sm p-2 focus:outline-none focus:border-brand-orange" value="⚡ ALL-IN SATURDAY: $1 WINGS AT KICKOFF!">
                        </div>

                        <div>
                            <label class="block text-xs font-heading text-gray-400 mb-1">ALERT BODY COPY</label>
                            <textarea id="alertBodyInput" rows="3" class="w-full bg-zinc-900 border border-zinc-700 text-white text-sm p-2 focus:outline-none focus:border-brand-orange">10 HD Screens. Cold Pitchers. House-Smoked Wings. Show this alert to your server for 15% OFF total food order. Text SEVEN to 555-0199!</textarea>
                        </div>

                        <button onclick="triggerSimulatedPushAlert()" class="w-full bg-brand-orange hover:bg-brand-orangeHover text-black font-heading font-extrabold text-base py-3 skew-tag shadow-glow-orange">
                            <span class="skew-tag-inner"><i class="fa-solid fa-paper-plane mr-2"></i>BROADCAST LIVE ALERT BANNER</span>
                        </button>
                    </div>
                </div>

                <!-- High-Energy Promotional Copy Vault -->
                <div class="lg:col-span-2 glass-card p-6 space-y-4">
                    <h3 class="font-heading text-2xl font-bold text-white border-b border-zinc-800 pb-2">
                        BRAND PROMOTIONAL COPY <span class="text-brand-orange">LIBRARY</span>
                    </h3>

                    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                        <!-- Copy Box 1 -->
                        <div class="bg-black/80 border border-zinc-800 p-4 space-y-2 relative group">
                            <div class="flex items-center justify-between">
                                <span class="bg-brand-red text-white text-[10px] font-heading font-bold px-2 py-0.5">SMS CAMPAIGN</span>
                                <button onclick="copyPromoText(this)" class="text-xs text-brand-orange hover:underline font-heading"><i class="fa-solid fa-copy mr-1"></i>COPY</button>
                            </div>
                            <div class="font-heading text-lg font-bold text-white">🏈 GAME DAY TOUCHDOWN BLAST</div>
                            <p class="text-xs text-gray-300 font-mono leading-relaxed bg-zinc-900 p-2 border border-zinc-800">
                                "NO CHEAP SEATS HERE! Catch every Bucs & Fins drive on 10 HD 4K screens at SEVEN. $1 Smoked Wings during play & $15 Draft Pitchers. Text BUCS to 555-0199 for a free tailgate shot at halftime! 1100 El Jobean Rd."
                            </p>
                        </div>

                        <!-- Copy Box 2 -->
                        <div class="bg-black/80 border border-zinc-800 p-4 space-y-2 relative group">
                            <div class="flex items-center justify-between">
                                <span class="bg-brand-orange text-black text-[10px] font-heading font-bold px-2 py-0.5">PUSH ALERTS</span>
                                <button onclick="copyPromoText(this)" class="text-xs text-brand-orange hover:underline font-heading"><i class="fa-solid fa-copy mr-1"></i>COPY</button>
                            </div>
                            <div class="font-heading text-lg font-bold text-white">💥 UFC FIGHT NIGHT KNOCKOUT</div>
                            <p class="text-xs text-gray-300 font-mono leading-relaxed bg-zinc-900 p-2 border border-zinc-800">
                                "MAIN CARD SOUND ON! The baddest fights in town deserve the baddest food. $14 Nacho Buckets & $4 Cold Drafts all night long. Seats fill fast — get here before 8PM! SEVEN SPORTS BAR."
                            </p>
                        </div>

                        <!-- Copy Box 3 -->
                        <div class="bg-black/80 border border-zinc-800 p-4 space-y-2 relative group">
                            <div class="flex items-center justify-between">
                                <span class="bg-amber-500 text-black text-[10px] font-heading font-bold px-2 py-0.5">WEEKDAY PUSH</span>
                                <button onclick="copyPromoText(this)" class="text-xs text-brand-orange hover:underline font-heading"><i class="fa-solid fa-copy mr-1"></i>COPY</button>
                            </div>
                            <div class="font-heading text-lg font-bold text-white">🧠 TRIVIA & SMASH NIGHT</div>
                            <p class="text-xs text-gray-300 font-mono leading-relaxed bg-zinc-900 p-2 border border-zinc-800">
                                "THINK YOU KNOW SPORTS? Prove it tonight at 7PM! $12 Triple Overtime Smash Burgers + Half-Price Craft Drafts for all participants. House cash prizes for top 3 teams!"
                            </p>
                        </div>

                        <!-- Copy Box 4 -->
                        <div class="bg-black/80 border border-zinc-800 p-4 space-y-2 relative group">
                            <div class="flex items-center justify-between">
                                <span class="bg-green-600 text-white text-[10px] font-heading font-bold px-2 py-0.5">HAPPY HOUR</span>
                                <button onclick="copyPromoText(this)" class="text-xs text-brand-orange hover:underline font-heading"><i class="fa-solid fa-copy mr-1"></i>COPY</button>
                            </div>
                            <div class="font-heading text-lg font-bold text-white">🍺 DAILY POWER HOUR (4-7PM)</div>
                            <p class="text-xs text-gray-300 font-mono leading-relaxed bg-zinc-900 p-2 border border-zinc-800">
                                "CLOCK OUT & SMASH IN. $3 Domestic Bottles, $4 Craft Drafts, and $8 Bang Bang Shrimp appetizers every day from 4 to 7 PM. Port Charlotte's hardest working happy hour."
                            </p>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>

    <!-- MODAL 1: SHOPPING CART MODAL -->
    <div id="cartModal" class="fixed inset-0 bg-black/90 z-50 hidden flex items-center justify-center p-4 backdrop-blur-md">
        <div class="bg-zinc-950 border border-brand-orange max-w-lg w-full p-6 relative space-y-4 shadow-glow-orange max-h-[90vh] overflow-y-auto">
            <button onclick="closeCartModal()" class="absolute right-4 top-4 text-gray-400 hover:text-white text-xl">
                <i class="fa-solid fa-xmark"></i>
            </button>

            <h3 class="font-heading text-3xl font-extrabold text-white border-b border-zinc-800 pb-2">
                YOUR GAME DAY <span class="text-brand-orange">ORDER</span>
            </h3>

            <!-- Cart Items Container -->
            <div id="cartItemsList" class="space-y-3 min-h-[120px]">
                <!-- Injected JS -->
            </div>

            <!-- Pricing Summary -->
            <div class="border-t border-zinc-800 pt-3 space-y-1.5 text-sm">
                <div class="flex justify-between text-gray-400">
                    <span>Subtotal</span>
                    <span id="cartSubtotal" class="text-white font-mono">$0.00</span>
                </div>
                <div class="flex justify-between text-gray-400">
                    <span>FL Sales Tax (7%)</span>
                    <span id="cartTax" class="text-white font-mono">$0.00</span>
                </div>
                <div class="flex justify-between text-gray-400">
                    <span>VIP Member Discount (10%)</span>
                    <span id="cartDiscount" class="text-brand-orange font-mono">-$0.00</span>
                </div>
                <div class="flex justify-between text-lg font-heading font-bold text-white border-t border-zinc-800 pt-2">
                    <span>ESTIMATED TOTAL</span>
                    <span id="cartTotal" class="text-brand-orange font-mono">$0.00</span>
                </div>
            </div>

            <!-- Order Pickup Time Select -->
            <div class="space-y-1">
                <label class="block text-xs font-heading text-gray-400">PICKUP / TABLE TIME</label>
                <select id="pickupTime" class="w-full bg-zinc-900 border border-zinc-700 text-white text-sm p-2">
                    <option>ASAP (Approx 15-20 Mins)</option>
                    <option>At Kickoff (30 Mins)</option>
                    <option>Halftime Pickup</option>
                </select>
            </div>

            <button onclick="checkoutOrder()" class="w-full bg-brand-orange hover:bg-brand-orangeHover text-black font-heading font-extrabold text-lg py-3 skew-tag shadow-glow-orange">
                <span class="skew-tag-inner"><i class="fa-solid fa-check mr-2"></i>SUBMIT ORDER TO KITCHEN</span>
            </button>
        </div>
    </div>

    <!-- MODAL 2: TABLE RESERVATION MODAL -->
    <div id="reservationModal" class="fixed inset-0 bg-black/90 z-50 hidden flex items-center justify-center p-4 backdrop-blur-md">
        <div class="bg-zinc-950 border border-brand-red max-w-md w-full p-6 relative space-y-4">
            <button onclick="closeReservationModal()" class="absolute right-4 top-4 text-gray-400 hover:text-white text-xl">
                <i class="fa-solid fa-xmark"></i>
            </button>

            <h3 class="font-heading text-2xl font-extrabold text-white border-b border-zinc-800 pb-2">
                RESERVE A <span class="text-brand-red">GAME DAY BOOTH</span>
            </h3>

            <form onsubmit="handleReservationSubmit(event)" class="space-y-3">
                <div>
                    <label class="block text-xs font-heading text-gray-400 mb-1">EVENT / MATCH</label>
                    <input type="text" id="resEventInput" class="w-full bg-zinc-900 border border-zinc-700 text-white text-sm p-2" value="NFL Sunday Broadcast" readonly>
                </div>
                <div>
                    <label class="block text-xs font-heading text-gray-400 mb-1">YOUR NAME</label>
                    <input type="text" required placeholder="e.g. Coach Smith" class="w-full bg-zinc-900 border border-zinc-700 text-white text-sm p-2">
                </div>
                <div class="grid grid-cols-2 gap-2">
                    <div>
                        <label class="block text-xs font-heading text-gray-400 mb-1">PARTY SIZE</label>
                        <select class="w-full bg-zinc-900 border border-zinc-700 text-white text-sm p-2">
                            <option>2 Fans</option>
                            <option selected>4 Fans (Standard Booth)</option>
                            <option>6-8 Fans (High Top)</option>
                            <option>10+ Tailgate Party</option>
                        </select>
                    </div>
                    <div>
                        <label class="block text-xs font-heading text-gray-400 mb-1">PHONE NUMBER</label>
                        <input type="tel" required placeholder="(941) 555-0199" class="w-full bg-zinc-900 border border-zinc-700 text-white text-sm p-2">
                    </div>
                </div>

                <button type="submit" class="w-full bg-brand-red hover:bg-red-700 text-white font-heading font-extrabold text-lg py-3 skew-tag">
                    <span class="skew-tag-inner"><i class="fa-solid fa-lock mr-2"></i>CONFIRM BOOTH LOCK</span>
                </button>
            </form>
        </div>
    </div>

    <!-- MODAL 3: QR CODE PASS MODAL -->
    <div id="qrModal" class="fixed inset-0 bg-black/90 z-50 hidden flex items-center justify-center p-4 backdrop-blur-md">
        <div class="bg-zinc-950 border border-brand-orange max-w-xs w-full p-6 text-center space-y-4 relative">
            <button onclick="closeQRModal()" class="absolute right-4 top-4 text-gray-400 hover:text-white text-xl">
                <i class="fa-solid fa-xmark"></i>
            </button>

            <div class="font-heading font-bold text-xl text-white">SCAN AT THE BAR</div>
            
            <div class="bg-white p-4 inline-block border-4 border-brand-orange">
                <!-- SVG Generated QR Code -->
                <svg width="180" height="180" viewBox="0 0 100 100" class="mx-auto">
                    <rect width="100" height="100" fill="#FFFFFF"/>
                    <!-- QR Pattern visual representation -->
                    <path d="M10,10 h30 v30 h-30 z M15,15 h20 v20 h-20 z M20,20 h10 v10 h-10 z" fill="#000"/>
                    <path d="M60,10 h30 v30 h-30 z M65,15 h20 v20 h-20 z M70,20 h10 v10 h-10 z" fill="#000"/>
                    <path d="M10,60 h30 v30 h-30 z M15,65 h20 v20 h-20 z M20,70 h10 v10 h-10 z" fill="#000"/>
                    <rect x="45" y="15" width="8" height="25" fill="#000"/>
                    <rect x="15" y="45" width="25" height="8" fill="#000"/>
                    <rect x="50" y="50" width="15" height="15" fill="#FF6B00"/>
                    <rect x="70" y="60" width="20" height="20" fill="#000"/>
                    <rect x="50" y="80" width="15" height="10" fill="#000"/>
                </svg>
            </div>

            <div class="text-xs text-gray-300 font-mono">
                MEMBER ID: #777-PC-GRILL <br>
                <span class="text-brand-orange">850 ACTIVE REWARD POINTS</span>
            </div>
        </div>
    </div>

    <!-- PUSH ALERT BANNER OVERLAY SIMULATOR -->
    <div id="simulatedPushBanner" class="fixed top-16 left-1/2 -translate-x-1/2 z-50 max-w-md w-11/12 bg-zinc-900 border-2 border-brand-orange p-4 shadow-2xl transition-all transform -translate-y-32 opacity-0 pointer-events-none">
        <div class="flex items-start gap-3">
            <div class="bg-brand-orange text-black p-2 text-xl">
                <i class="fa-solid fa-bell"></i>
            </div>
            <div class="space-y-1 flex-1">
                <div class="flex items-center justify-between">
                    <span class="text-[10px] font-heading text-brand-orange uppercase">SEVEN SPORTS BAR ALERT</span>
                    <span class="text-[10px] text-gray-500">JUST NOW</span>
                </div>
                <div id="simHeadline" class="font-heading font-bold text-white text-sm">⚡ ALL-IN SATURDAY SPECIAL</div>
                <div id="simBody" class="text-xs text-gray-300">Show this alert to your server for 15% OFF total food order.</div>
            </div>
            <button onclick="hideSimulatedPushAlert()" class="text-gray-500 hover:text-white"><i class="fa-solid fa-xmark"></i></button>
        </div>
    </div>

    <script>
        /* ==========================================================================
           STATE MANAGEMENT & DATA STORE
           ========================================================================== */
        
        // Admin Live Editing State
        let adminMode = false;

        // User Rewards & Cart State
        let userPoints = 850;
        let cart = [];

        // Menu Data Knowledge Base (Appetizers, Wings, Burgers, Handhelds, Salads)
        let menuCategories = ['ALL', 'APPETIZERS', 'WINGS', 'BURGERS', 'HANDHELDS', 'SALADS', 'COLD DRAFTS'];

        let menuItems = [
            {
                id: 'app-1',
                category: 'APPETIZERS',
                name: 'BANG BANG SHRIMP',
                price: 14.00,
                description: 'Crispy fried jumbo shrimp tossed in our house-made spicy sweet bang-bang sauce.',
                spicy: true,
                popular: true,
                image: 'https://images.unsplash.com/photo-1565557623262-b51c2513a641?auto=format&fit=crop&w=400&q=80'
            },
            {
                id: 'app-2',
                category: 'APPETIZERS',
                name: 'LOADED TAILGATE NACHOS',
                price: 16.00,
                description: 'Fresh tortilla chips piled high with house smoked pulled pork, warm queso, jalapenos & pico.',
                spicy: false,
                popular: true,
                image: 'https://images.unsplash.com/photo-1513456852971-30c0b8199d4d?auto=format&fit=crop&w=400&q=80'
            },
            {
                id: 'wing-1',
                category: 'WINGS',
                name: '10PC SMOKED & CRISP BONE-IN WINGS',
                price: 16.50,
                description: 'Hickory smoked then flash-fried. Sauces: Buffalo, BBQ, Garlic Parm, Mango Habanero, Hot Honey.',
                spicy: true,
                popular: true,
                image: 'https://images.unsplash.com/photo-1567620832903-9fc6debc209f?auto=format&fit=crop&w=400&q=80'
            },
            {
                id: 'wing-2',
                category: 'WINGS',
                name: 'BONELESS WING BUCKET (12PC)',
                price: 14.00,
                description: 'Hand-breaded tender chicken bites drenched in your favorite craft sauce.',
                spicy: false,
                popular: false,
                image: 'https://images.unsplash.com/photo-1527477396000-e27163b481c2?auto=format&fit=crop&w=400&q=80'
            },
            {
                id: 'burg-1',
                category: 'BURGERS',
                name: 'TRIPLE OVERTIME SMASH BURGER',
                price: 15.00,
                description: 'Three seared beef smash patties, double American cheese, caramelized onions & Seven secret sauce.',
                spicy: false,
                popular: true,
                image: 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=400&q=80'
            },
            {
                id: 'burg-2',
                category: 'BURGERS',
                name: 'BBQ BACON SMOKEHOUSE BURGER',
                price: 16.00,
                description: 'Thick cut Angus beef, thick bacon, onion rings, cheddar cheese & hickory BBQ glaze.',
                spicy: false,
                popular: false,
                image: 'https://images.unsplash.com/photo-1550547660-d9450f859349?auto=format&fit=crop&w=400&q=80'
            },
            {
                id: 'hand-1',
                category: 'HANDHELDS',
                name: 'PHILLY CHEESESTEAK SLAMMER',
                price: 15.50,
                description: 'Shaved ribeye steak, melted white American, grilled peppers and onions on a toasted hoagie.',
                spicy: false,
                popular: true,
                image: 'https://images.unsplash.com/photo-1509722747041-616f39b57569?auto=format&fit=crop&w=400&q=80'
            },
            {
                id: 'sal-1',
                category: 'SALADS',
                name: 'TAILGATE CAESAR SALAD',
                price: 11.00,
                description: 'Crisp romaine, garlic parmesan croutons, shaved parm & house Caesar dressing. Add chicken +$4.',
                spicy: false,
                popular: false,
                image: 'https://images.unsplash.com/photo-1546793665-c74683f339c1?auto=format&fit=crop&w=400&q=80'
            },
            {
                id: 'draft-1',
                category: 'COLD DRAFTS',
                name: 'ICE COLD DOMESTIC PITCHER (64OZ)',
                price: 12.00,
                description: 'Poured at sub-zero temp. Choice of Miller Lite, Yuengling, or Bud Light.',
                spicy: false,
                popular: true,
                image: 'https://images.unsplash.com/photo-1608270586620-248524c67de9?auto=format&fit=crop&w=400&q=80'
            }
        ];

        // Events List
        let eventsList = [
            { day: 'FRI', title: 'UFC FIGHT NIGHT', desc: 'Main card audio ON on all 10 screens', time: '8:00 PM' },
            { day: 'SAT', title: 'COLLEGE FOOTBALL DAY', desc: '$12 Craft Draft Pitchers & $1 Wings', time: 'ALL DAY' },
            { day: 'SUN', title: 'NFL SUNDAY TICKET', desc: 'Every game, every play broadcast live', time: '1:00 PM' },
            { day: 'TUE', title: 'TRIVIA & BURGER NIGHT', desc: '$12 Smash Burgers + Prizes', time: '7:00 PM' }
        ];

        let activeCategory = 'ALL';

        /* ==========================================================================
           INITIALIZATION & RENDERING
           ========================================================================== */

        window.onload = function() {
            initCanvasEmbers();
            renderCategoryTabs();
            renderMenuItems();
            renderEventsList();
            startCountdownTimer();
        };

        // Render Category Filter Buttons
        function renderCategoryTabs() {
            const container = document.getElementById('categoryContainer');
            container.innerHTML = menuCategories.map(cat => `
                <button onclick="setCategory('${cat}')" class="px-4 py-1.5 text-xs font-heading font-bold skew-tag border ${activeCategory === cat ? 'bg-brand-orange text-black border-brand-orange' : 'bg-zinc-900 text-gray-300 border-zinc-800 hover:border-zinc-600'} transition-all">
                    <span class="skew-tag-inner">${cat}</span>
                </button>
            `).join('');
        }

        function setCategory(cat) {
            activeCategory = cat;
            renderCategoryTabs();
            renderMenuItems();
        }

        // Render Menu Items with Live Admin Editable Attributes
        function renderMenuItems() {
            const grid = document.getElementById('menuGrid');
            const searchVal = document.getElementById('menuSearchInput').value.toLowerCase();

            let filtered = menuItems.filter(item => {
                const matchesCat = activeCategory === 'ALL' || item.category === activeCategory;
                const matchesSearch = item.name.toLowerCase().includes(searchVal) || item.description.toLowerCase().includes(searchVal);
                return matchesCat && matchesSearch;
            });

            if (filtered.length === 0) {
                grid.innerHTML = `<div class="col-span-full text-center py-12 text-gray-500 font-heading text-lg">NO MENU ITEMS FOUND MATCHING SELECTION</div>`;
                return;
            }

            grid.innerHTML = filtered.map(item => `
                <div class="glass-card p-4 space-y-3 relative group transition-all duration-300 hover:border-brand-orange/60">
                    <div class="relative h-44 overflow-hidden bg-zinc-900 border border-zinc-800">
                        <img src="${item.image}" alt="${item.name}" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" onerror="this.src='https://placehold.co/400x250/181818/FF6B00?text=SEVEN+GRILL'">
                        ${item.popular ? `<span class="absolute top-2 left-2 bg-brand-orange text-black font-heading font-bold text-[10px] px-2 py-0.5 skew-tag"><span class="skew-tag-inner">POPULAR</span></span>` : ''}
                        ${item.spicy ? `<span class="absolute top-2 right-2 bg-brand-red text-white text-[10px] px-2 py-0.5"><i class="fa-solid fa-pepper-hot"></i> SPICY</span>` : ''}
                    </div>

                    <div class="space-y-1">
                        <div class="flex items-start justify-between gap-2">
                            <h3 class="font-heading font-extrabold text-xl text-white tracking-wide leading-tight ${adminMode ? 'border-b border-amber-500/50 bg-amber-500/10 px-1' : ''}" 
                                ${adminMode ? `contenteditable="true" onblur="updateItemName('${item.id}', this.innerText)"` : ''}>
                                ${item.name}
                            </h3>
                            <span class="font-heading font-extrabold text-xl text-brand-orange font-mono ${adminMode ? 'border-b border-amber-500 bg-amber-500/20 px-1' : ''}"
                                ${adminMode ? `contenteditable="true" onblur="updateItemPrice('${item.id}', this.innerText)"` : ''}>
                                $${item.price.toFixed(2)}
                            </span>
                        </div>
                        <p class="text-xs text-gray-300 leading-relaxed font-roboto">${item.description}</p>
                    </div>

                    <div class="pt-2 flex items-center justify-between">
                        <button onclick="addToCart('${item.id}')" class="w-full bg-brand-orange hover:bg-brand-orangeHover text-black font-heading font-bold text-sm py-2 skew-tag transition-all shadow-glow-orange">
                            <span class="skew-tag-inner"><i class="fa-solid fa-plus mr-1.5"></i>ADD TO ORDER</span>
                        </button>
                    </div>
                </div>
            `).join('');
        }

        // Filter Menu Engine Functions
        function filterMenu() {
            renderMenuItems();
        }

        function filterSpicyOnly() {
            const btn = document.getElementById('spicyBtn');
            btn.classList.toggle('bg-brand-red');
            btn.classList.toggle('text-white');
            
            if(btn.classList.contains('bg-brand-red')) {
                const filtered = menuItems.filter(i => i.spicy);
                renderFilteredItems(filtered);
            } else {
                renderMenuItems();
            }
        }

        function renderFilteredItems(items) {
            const grid = document.getElementById('menuGrid');
            grid.innerHTML = items.map(item => `
                <div class="glass-card p-4 space-y-3">
                    <h3 class="font-heading font-bold text-xl text-white">${item.name}</h3>
                    <p class="text-xs text-gray-300">${item.description}</p>
                    <div class="text-brand-orange font-mono font-bold">$${item.price.toFixed(2)}</div>
                    <button onclick="addToCart('${item.id}')" class="w-full bg-brand-orange text-black font-heading font-bold py-1.5">ADD TO ORDER</button>
                </div>
            `).join('');
        }

        /* ==========================================================================
           TASK 1: MANAGER LIVE INSTANT EDIT MODE
           ========================================================================== */

        function toggleAdminMode() {
            adminMode = !adminMode;
            const btnText = document.getElementById('adminBtnText');
            const adminBanner = document.getElementById('adminBanner');
            
            if (adminMode) {
                btnText.innerText = "EXIT EDIT MODE";
                adminBanner.classList.remove('hidden');
            } else {
                btnText.innerText = "MANAGER EDIT";
                adminBanner.classList.add('hidden');
            }
            renderMenuItems();
        }

        function updateItemName(id, newName) {
            const item = menuItems.find(i => i.id === id);
            if (item) {
                item.name = newName.trim();
            }
        }

        function updateItemPrice(id, newPriceText) {
            const item = menuItems.find(i => i.id === id);
            if (item) {
                const parsed = parseFloat(newPriceText.replace('$', '').trim());
                if (!isNaN(parsed)) {
                    item.price = parsed;
                }
            }
            renderMenuItems();
        }

        /* ==========================================================================
           SHOPPING CART LOGIC
           ========================================================================== */

        function addToCart(itemId) {
            const item = menuItems.find(i => i.id === itemId);
            if (!item) return;

            const existing = cart.find(c => c.id === itemId);
            if (existing) {
                existing.qty += 1;
            } else {
                cart.push({ ...item, qty: 1 });
            }

            updateCartUI();
            playBeepSound();
        }

        function updateCartUI() {
            const cartCount = document.getElementById('cartCount');
            const totalQty = cart.reduce((sum, item) => sum + item.qty, 0);
            cartCount.innerText = totalQty;

            renderCartModalList();
        }

        function renderCartModalList() {
            const container = document.getElementById('cartItemsList');
            if (cart.length === 0) {
                container.innerHTML = `<div class="text-center py-8 text-gray-500 font-heading">YOUR GAME DAY ORDER IS EMPTY</div>`;
                document.getElementById('cartSubtotal').innerText = '$0.00';
                document.getElementById('cartTax').innerText = '$0.00';
                document.getElementById('cartDiscount').innerText = '-$0.00';
                document.getElementById('cartTotal').innerText = '$0.00';
                return;
            }

            let subtotal = 0;
            container.innerHTML = cart.map(item => {
                const itemSub = item.price * item.qty;
                subtotal += itemSub;
                return `
                    <div class="bg-zinc-900 p-3 border border-zinc-800 flex items-center justify-between">
                        <div>
                            <div class="font-heading font-bold text-white text-sm">${item.name}</div>
                            <div class="text-xs text-brand-orange font-mono">$${item.price.toFixed(2)} x ${item.qty} = $${itemSub.toFixed(2)}</div>
                        </div>
                        <div class="flex items-center gap-2">
                            <button onclick="changeQty('${item.id}', -1)" class="w-6 h-6 bg-zinc-800 text-white font-bold text-xs flex items-center justify-center">-</button>
                            <span class="text-xs font-mono text-white">${item.qty}</span>
                            <button onclick="changeQty('${item.id}', 1)" class="w-6 h-6 bg-zinc-800 text-white font-bold text-xs flex items-center justify-center">+</button>
                        </div>
                    </div>
                `;
            }).join('');

            const tax = subtotal * 0.07;
            const discount = subtotal * 0.10; // VIP Member 10%
            const total = subtotal + tax - discount;

            document.getElementById('cartSubtotal').innerText = `$${subtotal.toFixed(2)}`;
            document.getElementById('cartTax').innerText = `$${tax.toFixed(2)}`;
            document.getElementById('cartDiscount').innerText = `-$${discount.toFixed(2)}`;
            document.getElementById('cartTotal').innerText = `$${total.toFixed(2)}`;
        }

        function changeQty(id, delta) {
            const item = cart.find(c => c.id === id);
            if (!item) return;
            item.qty += delta;
            if (item.qty <= 0) {
                cart = cart.filter(c => c.id !== id);
            }
            updateCartUI();
        }

        function openCartModal() {
            renderCartModalList();
            document.getElementById('cartModal').classList.remove('hidden');
        }

        function closeCartModal() {
            document.getElementById('cartModal').classList.add('hidden');
        }

        function checkoutOrder() {
            if (cart.length === 0) return;
            alert("🏈 ORDER TRANSMITTED TO SEVEN KITCHEN! Pickup time logged. Prepare for high energy!");
            cart = [];
            updateCartUI();
            closeCartModal();
        }

        /* ==========================================================================
           TASK 2: EVENTS & REWARDS LOGIC
           ========================================================================== */

        function renderEventsList() {
            const container = document.getElementById('eventsList');
            container.innerHTML = eventsList.map(ev => `
                <div class="bg-black/80 border-l-2 border-brand-orange p-3 flex items-center justify-between text-xs">
                    <div>
                        <span class="bg-brand-orange text-black font-heading font-bold px-1.5 py-0.5 text-[10px] mr-2">${ev.day}</span>
                        <span class="font-heading font-bold text-white text-sm">${ev.title}</span>
                        <div class="text-gray-400 font-roboto">${ev.desc}</div>
                    </div>
                    <div class="font-mono text-brand-orange font-bold">${ev.time}</div>
                </div>
            `).join('');
        }

        function startCountdownTimer() {
            let totalSeconds = 180000;
            setInterval(() => {
                totalSeconds--;
                if (totalSeconds < 0) totalSeconds = 180000;
                
                const days = Math.floor(totalSeconds / 86400);
                const hours = Math.floor((totalSeconds % 86400) / 3600);
                const mins = Math.floor((totalSeconds % 3600) / 60);

                const countBox = document.getElementById('countdownBox');
                if (countBox) {
                    countBox.innerText = `${String(days).padStart(2, '0')}d : ${String(hours).padStart(2, '0')}h : ${String(mins).padStart(2, '0')}m`;
                }
            }, 1000);
        }

        function triggerRewardSpin() {
            const box = document.getElementById('rewardBoxDisplay');
            box.innerHTML = `
                <div class="text-4xl text-brand-orange animate-spin"><i class="fa-solid fa-sync"></i></div>
                <div class="font-heading text-xl font-bold text-white">SPINNING THE SEVEN GAME DAY WHEEL...</div>
            `;

            setTimeout(() => {
                const prizes = [
                    '🎉 YOU WON: FREE ORDER OF BANG BANG SHRIMP!',
                    '🍺 YOU WON: $3 CRAFT DRAFT DISCOUNTS TODAY',
                    '🏆 YOU WON: 100 BONUS VIP FAN REWARD POINTS',
                    '🔥 YOU WON: $5 OFF ANY BURGER BUCKET'
                ];
                const prize = prizes[Math.floor(Math.random() * prizes.length)];
                
                box.innerHTML = `
                    <div class="text-3xl text-brand-orange"><i class="fa-solid fa-trophy"></i></div>
                    <div class="font-heading text-2xl font-bold text-amber-400">${prize}</div>
                    <div class="text-xs text-gray-300">Show this voucher to your server at 1100 El Jobean Rd</div>
                `;

                addPerkToList(prize);
            }, 1500);
        }

        function addPerkToList(prizeText) {
            const list = document.getElementById('claimedPerksList');
            const div = document.createElement('div');
            div.className = "bg-zinc-900 p-3 border-l-2 border-brand-orange flex items-center justify-between text-sm";
            div.innerHTML = `
                <div>
                    <span class="font-bold text-white">${prizeText}</span>
                    <div class="text-xs text-gray-400">Claimable at bar</div>
                </div>
                <button onclick="usePerk(this)" class="bg-brand-orange text-black font-heading font-bold text-xs px-3 py-1">REDEEM</button>
            `;
            list.prepend(div);
        }

        function usePerk(btn) {
            btn.parentElement.remove();
            alert("PERK REDEEMED AT SEVEN SPORTS BAR!");
        }

        function addBonusPoints(pts) {
            userPoints += pts;
            document.getElementById('userPointsVal').innerText = `${userPoints} PTS`;
            const pct = Math.min(100, Math.floor((userPoints / 1000) * 100));
            document.getElementById('progressBarInner').style.width = `${pct}%`;
        }

        function openSpinWheelModal() {
            navigateTo('rewards');
            triggerRewardSpin();
        }

        /* ==========================================================================
           TASK 3: PROMO ALERTS SYSTEM LOGIC
           ========================================================================== */

        const presetPromos = {
            nfl: {
                headline: "🏈 TOUCHDOWN DEALS AT KICKOFF!",
                body: "10 HD Screens. $1 Smoked Wings during all Bucs drives + $15 Draft Pitchers. Text BUCS to 555-0199 for a free tailgate shot!"
            },
            ufc: {
                headline: "💥 UFC MAIN CARD SOUND ON!",
                body: "Main event on all screens! $14 Nacho Buckets & $4 Cold Drafts starting at 8 PM. SEVEN SPORTS BAR - 1100 El Jobean Rd."
            },
            trivia: {
                headline: "🧠 TRIVIA & $12 SMASH BURGERS",
                body: "Prove you know sports tonight at 7PM! $12 Smash Burgers + Half-Price Craft Drafts. Cash prizes for top 3 teams!"
            },
            happyhour: {
                headline: "🍺 HEAVY HITTER HAPPY HOUR (4-7PM)",
                body: "$3 Domestic Bottles, $4 Craft Drafts, and $8 Bang Bang Shrimp. Port Charlotte's hardest working happy hour."
            }
        };

        function loadPresetPromo() {
            const type = document.getElementById('promoPresetSelect').value;
            const preset = presetPromos[type];
            if (preset) {
                document.getElementById('alertHeadlineInput').value = preset.headline;
                document.getElementById('alertBodyInput').value = preset.body;
            }
        }

        function triggerSimulatedPushAlert() {
            const headline = document.getElementById('alertHeadlineInput').value;
            const body = document.getElementById('alertBodyInput').value;

            document.getElementById('simHeadline').innerText = headline;
            document.getElementById('simBody').innerText = body;

            const banner = document.getElementById('simulatedPushBanner');
            banner.classList.remove('-translate-y-32', 'opacity-0', 'pointer-events-none');
            banner.classList.add('translate-y-0', 'opacity-100');

            playBeepSound();

            setTimeout(() => {
                hideSimulatedPushAlert();
            }, 6000);
        }

        function hideSimulatedPushAlert() {
            const banner = document.getElementById('simulatedPushBanner');
            banner.classList.add('-translate-y-32', 'opacity-0', 'pointer-events-none');
            banner.classList.remove('translate-y-0', 'opacity-100');
        }

        function copyPromoText(btn) {
            const text = btn.parentElement.nextElementSibling.nextElementSibling.innerText;
            navigator.clipboard ? navigator.clipboard.writeText(text) : document.execCommand('copy');
            btn.innerText = 'COPIED!';
            setTimeout(() => btn.innerText = 'COPY', 2000);
        }

        /* ==========================================================================
           BBQ SIZZLE CANVAS & WEB AUDIO SYNTHESIZER
           ========================================================================== */

        let audioCtx = null;
        let sizzleGainNode = null;
        let isAudioPlaying = false;

        function toggleSizzleAudio() {
            const icon = document.getElementById('audioIcon');
            const text = document.getElementById('audioText');

            if (!isAudioPlaying) {
                startSizzleSynthesizer();
                isAudioPlaying = true;
                icon.className = "fa-solid fa-volume-high text-brand-orange animate-pulse";
                text.innerText = "GRILL SIZZLE [ON]";
            } else {
                stopSizzleSynthesizer();
                isAudioPlaying = false;
                icon.className = "fa-solid fa-volume-xmark text-brand-orange";
                text.innerText = "GRILL SIZZLE [OFF]";
            }
        }

        function startSizzleSynthesizer() {
            if (!audioCtx) {
                audioCtx = new (window.AudioContext || window.webkitAudioContext)();
            }

            const bufferSize = audioCtx.sampleRate * 2;
            const noiseBuffer = audioCtx.createBuffer(1, bufferSize, audioCtx.sampleRate);
            const output = noiseBuffer.getChannelData(0);

            for (let i = 0; i < bufferSize; i++) {
                output[i] = Math.random() * 2 - 1;
            }

            const whiteNoise = audioCtx.createBufferSource();
            whiteNoise.buffer = noiseBuffer;
            whiteNoise.loop = true;

            const sizzleFilter = audioCtx.createBiquadFilter();
            sizzleFilter.type = 'highpass';
            sizzleFilter.frequency.value = 2500;

            sizzleGainNode = audioCtx.createGain();
            sizzleGainNode.gain.value = 0.08;

            whiteNoise.connect(sizzleFilter);
            sizzleFilter.connect(sizzleGainNode);
            sizzleGainNode.connect(audioCtx.destination);

            whiteNoise.start();
        }

        function stopSizzleSynthesizer() {
            if (sizzleGainNode) {
                sizzleGainNode.gain.setTargetAtTime(0, audioCtx.currentTime, 0.1);
            }
        }

        function playBeepSound() {
            try {
                if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
                const osc = audioCtx.createOscillator();
                const gain = audioCtx.createGain();
                osc.type = 'sine';
                osc.frequency.setValueAtTime(880, audioCtx.currentTime);
                gain.gain.setValueAtTime(0.1, audioCtx.currentTime);
                gain.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.15);
                osc.connect(gain);
                gain.connect(audioCtx.destination);
                osc.start();
                osc.stop(audioCtx.currentTime + 0.15);
            } catch(e){}
        }

        /* Canvas Particle Embers */
        function initCanvasEmbers() {
            const canvas = document.getElementById('sizzleCanvas');
            const ctx = canvas.getContext('2d');
            let width = canvas.width = window.innerWidth;
            let height = canvas.height = window.innerHeight;

            window.addEventListener('resize', () => {
                width = canvas.width = window.innerWidth;
                height = canvas.height = window.innerHeight;
            });

            const particles = [];
            const maxParticles = 40;

            for (let i = 0; i < maxParticles; i++) {
                particles.push({
                    x: Math.random() * width,
                    y: height + Math.random() * 100,
                    size: Math.random() * 3 + 1,
                    speedY: Math.random() * 1.5 + 0.5,
                    speedX: (Math.random() - 0.5) * 0.8,
                    alpha: Math.random() * 0.7 + 0.3,
                    color: Math.random() > 0.3 ? '#FF6B00' : '#CC1F2D'
                });
            }

            function animateCanvas() {
                ctx.clearRect(0, 0, width, height);

                particles.forEach(p => {
                    p.y -= p.speedY;
                    p.x += p.speedX;
                    p.alpha -= 0.002;

                    if (p.y < 0 || p.alpha <= 0) {
                        p.y = height + Math.random() * 20;
                        p.x = Math.random() * width;
                        p.alpha = Math.random() * 0.7 + 0.3;
                    }

                    ctx.save();
                    ctx.globalAlpha = p.alpha;
                    ctx.fillStyle = p.color;
                    ctx.shadowBlur = 8;
                    ctx.shadowColor = p.color;
                    ctx.beginPath();
                    ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
                    ctx.fill();
                    ctx.restore();
                });

                requestAnimationFrame(animateCanvas);
            }

            animateCanvas();
        }

        /* Nav Helpers */
        function navigateTo(sectionId) {
            const el = document.getElementById(sectionId + 'Module') || document.getElementById(sectionId + 'Section');
            if (el) {
                el.scrollIntoView({ behavior: 'smooth' });
            }
        }

        function openReservationModal(eventName) {
            if (eventName) {
                document.getElementById('resEventInput').value = eventName;
            }
            document.getElementById('reservationModal').classList.remove('hidden');
        }

        function closeReservationModal() {
            document.getElementById('reservationModal').classList.add('hidden');
        }

        function handleReservationSubmit(e) {
            e.preventDefault();
            alert("🔥 GAME DAY BOOTH LOCKED IN! We will send a confirmation SMS.");
            closeReservationModal();
        }

        function showQRCodeModal() {
            document.getElementById('qrModal').classList.remove('hidden');
        }

        function closeQRModal() {
            document.getElementById('qrModal').classList.add('hidden');
        }
    </script>
</body>
</html>