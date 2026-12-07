# -*- coding: utf-8 -*-
"""Aula 21 -- Wishes & Regrets (wish / if only).

Modelo FALA (aula IMPAR, REGRA 29): dialogo line-by-line + 3 role-plays, sem ic-reading.
Sotaques (CURRICULO V3, linha 21): frances (listening 1 = Camille, francesa; dialogo = Julien,
frances) + americano (listening 2 = Tom, de Minnesota).
Callback da aula 20: reported speech + a rumor, to gossip, hearsay, firsthand, to exaggerate,
straight from the horse's mouth, to take something with a pinch of salt.
Veiculo: um trem noturno Paris-Nice, uma francesa que recusou um ano na Australia e um americano
que perdeu o espanhol da avo. Nao usa as cachorras, a casa, a cidade pequena nem a mudanca de SP
(REGRA DO FATO UNICO). ZERO profissional.
Eixo intercultural: COMO cada cultura fala de arrependimento -- o frances lamenta em voz alta e
filosofa ("c'est la vie"); o americano diz "no regrets" e transforma tudo em licao.
Gramatica: wish + past simple / could (presente), wish + past perfect (passado), wish + would
(comportamento de outra pessoa), if only (versao mais forte). Liga com a 2a e 3a condicional
(aulas 13 e 15): o mesmo "passo para tras" no tempo verbal.
Vocab de aulas anteriores que NAO pode voltar como novo: a regret, hindsight, in retrospect,
to dwell on something, water under the bridge, to have second thoughts, wishful thinking.
"""

LESSON = {
    'n': 21,
    'model': 'speech',
    'menu_title': 'Wishes &amp; Regrets',
    'menu_desc': 'A Frenchwoman who said no to Australia, an American who lost his grandmother&rsquo;s Spanish and a '
                 'night train to Nice. Tonight, wish and if only &mdash; for the present, for the past and for other '
                 'people',
    'grammar_point': 'wish and if only: wish + past simple or could (now), wish + past perfect (the past) and wish + would (other people)',
    'chapter_tag': 'If Only',
    'title_html': 'Wishes &amp; <span class="accent">Regrets</span>',
    'title_sub': 'Things you would change now, things you would change in the past &mdash; and how each culture talks about them.',
    'phases': ['First Words', 'The Words of Your World', 'The Code', 'Many Englishes',
               'Practice', 'Your Turn', 'Wrap-Up'],
    'imgs': {
        'hero': 'https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=1400&q=80',
        'warmup': 'https://images.unsplash.com/photo-1444723121867-7a241cacace9?w=1400&q=80',
        'vocab': 'https://images.unsplash.com/photo-1455390582262-044cdead277a?w=1400&q=80',
        'ch3': 'https://images.unsplash.com/photo-1519677100203-a0e668c92439?w=1400&q=80',
        'ch4': 'https://images.unsplash.com/photo-1474487548417-781cb71495f3?w=1400&q=80',
        'ch5': 'https://images.unsplash.com/photo-1526778548025-fa2f459cd5c1?w=1400&q=80',
        'ch6': 'https://images.unsplash.com/photo-1553531384-cc64ac80f931?w=1400&q=80',
        'ch7': 'https://images.unsplash.com/photo-1416879595882-3373a0480b5b?w=1400&q=80',
        'card': 'https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=600&q=80',
    },

    # ------------------------------------------------------------ chapter 1
    'warmup': {
        'heading': 'Last Time, <span class="accent">Other People&rsquo;s Words</span>',
        'callback': 'Tell me something a person told you this week, in reported speech, and use one word from last '
                    'week: a rumor, to gossip, hearsay, firsthand, to exaggerate, straight from the horse&rsquo;s mouth.',
        'question': 'Then: if you could change one small thing in your life right now, what would it be?',
    },
    'framing': {
        'heading': 'If I Could <span class="accent">Go Back</span>',
        'steps': [('The Words', 'nostalgic, bittersweet, to miss out on...'),
                  ('The Code', 'I wish I knew, I wish I had known, I wish you would, if only'),
                  ('Many Englishes', 'a Frenchwoman, an American and a Frenchman on regret')],
        'note': 'Last week, other people&rsquo;s words. Tonight, our own <strong>wishes</strong>: the things we '
                'would like to be different <strong>now</strong>, the things we would change in the '
                '<strong>past</strong> &mdash; and the things we wish <strong>other people</strong> would do. One '
                'small word does all three jobs: <em>wish</em>.',
    },
    'hook': {
        'label': 'No Regrets?',
        'heading': 'Is &ldquo;No Regrets&rdquo; <span class="accent">True?</span>',
        'line1': 'Many people say they have no regrets. Some say it proudly. Others say it because it is the polite '
                 'answer.',
        'line2': 'Do you believe them? In Brazil, do people talk openly about their regrets, or do they keep them '
                 'to themselves?',
    },

    # ------------------------------------------------------------ chapter 2
    'vocab_heading': 'Words for <span class="accent">Wishes and Regrets</span>',
    'vocab_sub': 'Twelve words &mdash; nine plain, three expressions',
    'vocab': [
        {'word': 'Nostalgic', 'icon': 'clock',
         'def': 'Feeling happy and a little sad when you think about the past',
         'ex': 'Old photos of my grandparents always make me nostalgic.',
         'match': 'happy and a little sad about the past'},
        {'word': 'Wistful', 'icon': 'moon',
         'def': 'Quietly sad because you want something you cannot have',
         'ex': 'She gave a wistful smile when she talked about Paris.',
         'match': 'quietly sad because you want something you cannot have'},
        {'word': 'Bittersweet', 'icon': 'heart',
         'def': 'Happy and sad at the same time',
         'ex': 'The last day of the trip was bittersweet.',
         'match': 'happy and sad at the same time'},
        {'word': 'Content', 'icon': 'sun',
         'def': 'Happy with what you have; not wanting more',
         'ex': 'He lives a simple life, and he is content.',
         'match': 'happy with what you have'},
        {'word': 'To envy', 'icon': 'eye',
         'def': 'To want what another person has',
         'ex': 'I envy people who speak three languages.',
         'match': 'to want what another person has'},
        {'word': 'To daydream', 'icon': 'cloud',
         'def': 'To think about pleasant things you would like to happen',
         'ex': 'On long train rides, I daydream about living by the sea.',
         'match': 'to think about pleasant things you would like to happen'},
        {'word': 'To long for something', 'icon': 'star',
         'def': 'To want something very much, often for a long time',
         'ex': 'After a month abroad, I longed for real Brazilian coffee.',
         'match': 'to want something very much, for a long time'},
        {'word': 'To miss out on something', 'icon': 'calendar',
         'def': 'To lose the chance to do or enjoy something',
         'ex': 'I was sick, so I missed out on the trip to the beach.',
         'match': 'to lose the chance to enjoy something'},
        {'word': 'To get over something', 'icon': 'refresh',
         'def': 'To feel normal again after something sad or difficult',
         'ex': 'It took her a year to get over the disappointment.',
         'match': 'to feel normal again after something sad'},
        {'word': 'To kick yourself', 'icon': 'alert', 'expr': True,
         'def': 'To be angry with yourself because you made a mistake or lost a chance',
         'ex': 'I could kick myself. I had the tickets and I forgot to go.',
         'match': 'to be angry with yourself for a mistake'},
        {'word': 'The grass is always greener on the other side', 'icon': 'leaf', 'expr': True,
         'def': 'Other people&rsquo;s lives always seem better than yours, but often they are not',
         'ex': 'She envies her sister in Lisbon, but the grass is always greener on the other side.',
         'match': 'other lives always seem better than yours'},
        {'word': 'No use crying over spilled milk', 'icon': 'shield', 'expr': True,
         'def': 'It is not useful to feel bad about something that you cannot change',
         'ex': 'You missed the train. No use crying over spilled milk &mdash; take the next one.',
         'match': 'do not feel bad about what you cannot change'},
    ],
    'vocabnote': 'Three of tonight&rsquo;s words are whole expressions: <strong>to kick yourself</strong>, '
                 '<strong>the grass is always greener on the other side</strong> and <strong>no use crying over '
                 'spilled milk</strong>. Notice the pair <strong>wistful</strong> and <strong>content</strong>: '
                 'the first one wants something it cannot have; the second one does not need it.',
    'pron': [
        'Wistful',
        'Bittersweet',
        'Nostalgic',
        "I wish I'd known that earlier.",
    ],
    'gapfill': [
        ('"Old photos of my grandparents always make me ', 'nostalgic', '."'),
        ('"She gave a ', 'wistful', ' smile when she talked about Paris."'),
        ('"The last day of the trip was ', 'bittersweet', '."'),
        ('"He lives a simple life, and he is ', 'content', '."'),
        ('"I ', 'envy', ' people who speak three languages."'),
        ('"On long train rides, I ', 'daydream', ' about living by the sea."'),
    ],

    # ------------------------------------------------------------ chapter 3 (The Code)
    'ch3': {
        'heading': 'One Word, <span class="accent">Three Jobs</span>',
        'sub': 'I wish I knew &middot; I wish I had known &middot; I wish you would &middot; if only',
    },
    'grammar': {
        'heading': 'Now, the Past <span class="accent">or Other People?</span>',
        'examples': [
            'I wish I <span style="color:#c2410c;font-weight:700">spoke</span> French. (I don\'t speak it.)',
            'I wish I <span style="color:#1d4ed8;font-weight:700">had learned</span> it when I was young. (I didn\'t.)',
            'I wish the trains <span style="color:#7c3aed;font-weight:700">would</span> arrive on time. (They never do.)',
            '<span style="color:#15803d;font-weight:700">If only</span> I <span style="color:#15803d;font-weight:700">had</span> more time!',
        ],
        'prompt': 'Look at the colored verbs. The first sentence is about NOW &mdash; so why is the verb in the past? '
                  'The second one is about the PAST &mdash; which tense does it use? In the third one, who do you '
                  'want to change: yourself or somebody else? And how is if only different from wish?',
        'rule_rows': [
            ('wish + past simple / could', 'A wish about NOW. The verb goes one step back.', 'I wish I <strong>lived</strong> by the sea. I wish I <strong>could</strong> stay.'),
            ('wish + were', 'A wish about NOW with be (were for everybody).', 'I wish it <strong>were</strong> Friday.'),
            ('wish + past perfect', 'A regret about the PAST. Two steps back.', 'I wish I <strong>had said</strong> yes.'),
            ('wish + would', 'You want OTHER people (or things) to change. Often annoyed.', 'I wish he <strong>would stop</strong> talking.'),
            ('if only + the same forms', 'A stronger, more emotional wish.', '<strong>If only</strong> I <strong>had known</strong>!'),
        ],
        'oneliner': 'now = past simple or could; the past = had + participle; other people = would; '
                    'if only = the same, with more feeling.',
    },
    'practice_heading': 'Which <span class="accent">Form?</span>',
    'practice_fill': [
        ('"I wish I ', 'had', ' more free time." (have &mdash; now)'),
        ('"I wish I ', 'could', ' speak Italian." (can &mdash; now)'),
        ('"I wish I ', 'had taken', ' that trip to Australia." (take &mdash; the past)'),
        ('"I wish my neighbor ', 'would turn down', ' his music." (turn down &mdash; another person)'),
        ('"If only it ', 'were', ' warmer today!" (be &mdash; now)'),
        ('"If only I ', 'had not sold', ' my old guitar." (not sell &mdash; the past)'),
    ],

    # ------------------------------------------------------------ chapter 4 (Many Englishes)
    'ch4': {
        'heading': 'Two French Voices <span class="accent">and an American</span>',
        'sub': 'French and American English &mdash; and two very different ways to talk about regret',
    },
    'dialogue': {
        'heading': 'The Night Train <span class="accent">to Nice</span>',
        'guest_name': 'Julien',
        'guest_key': 'julien',
        'guest_voice': 'french_m',
        'lines': [
            ('julien', 'Excuse me, is this seat free? Ah, you speak English. I wish I spoke it better.'),
            ('ana', 'Your English is great! I\'m Ana, from Brazil. Are you going to Nice too?'),
            ('julien', 'Yes, to see my grandchildren. I wish they lived closer. I only see them twice a year.'),
            ('ana', 'That must be hard. Do they call you?'),
            ('julien', 'Not enough. I wish they would call more. But they are teenagers, so, c\'est la vie.'),
            ('ana', 'I know the feeling. If only I had learned French when I was young. I\'d understand you better.'),
            ('julien', 'Me, I always <span class="vocab-highlight">envy</span> people who travel alone. I never did. Now I am seventy, and I feel a little <span class="vocab-highlight">wistful</span>.'),
            ('ana', 'Well, you\'re traveling alone right now, Julien. It\'s never too late.'),
        ],
        'comp': [
            ('Why is Julien going to Nice, and what does he wish about his grandchildren?',
             'To see his grandchildren. He wishes they lived closer, and he wishes they would call more.'),
            ('How does Julien react when he says the teenagers do not call?',
             'He accepts it: &ldquo;C&rsquo;est la vie.&rdquo;'),
            ('What does Julien envy, and how does he feel now?',
             'People who travel alone. He never did it, and at seventy he feels a little wistful.'),
        ],
    },
    'listenings': [
        {
            'file': 'a21_listening_camille.mp3',
            'voice': 'french_f',
            'label': 'Listening 1 &middot; France',
            'title': 'The Year I Said <span class="accent">No</span>',
            'blurb': 'A Frenchwoman from Lyon on the chance she missed at twenty-two. Sound first &mdash; no text.',
            'text': 'Hello, I\'m Camille, and I\'m from Lyon. When I was twenty-two, a friend invited me to work on a '
                    'farm in Australia for a year. I said no. I was afraid, and I didn\'t want to leave my boyfriend. '
                    'For years, I kicked myself. I wish I had said yes. I wish I had been braver. In France, we talk '
                    'about these things very openly. We complain, we sigh, we say, if only, and then we have another '
                    'glass of wine and we say, c\'est la vie. My American friends find this strange. They think I am '
                    'too negative. But for me, talking about a regret is how I get over it. And you know what? My '
                    'friend from the farm told me it rained for six months. So maybe the grass is always greener on '
                    'the other side. Today I am content. I just wish my French accent in English were a little less '
                    'strong.',
            'qs': [
                ('What chance did Camille miss at twenty-two, and why did she say no?',
                 'A year working on a farm in Australia. She was afraid, and she did not want to leave her boyfriend.'),
                ('How do the French talk about regret, according to Camille?',
                 'Very openly: they complain, sigh, say &ldquo;if only&rdquo; &mdash; and then say &ldquo;c&rsquo;est '
                 'la vie.&rdquo;'),
                ('What did her friend tell her about the farm, and what does Camille still wish today?',
                 'It rained for six months. Today she only wishes her French accent in English were less strong.'),
            ],
        },
        {
            'file': 'a21_listening_tom.mp3',
            'voice': 'arthur',
            'label': 'Listening 2 &middot; The United States',
            'title': 'No Regrets, <span class="accent">Just Lessons</span>',
            'blurb': 'An American from Minnesota on the language he lost and the American way of talking about the '
                     'past. Sound first &mdash; no text.',
            'text': 'Hi, I\'m Tom, and I live in Minneapolis. In America, we like to say, no regrets. Everything '
                    'happens for a reason. Every mistake is a lesson. Honestly, I think that\'s only half true. My '
                    'grandmother was from Mexico, and when I was a kid, she spoke Spanish to me. But I always answered '
                    'in English, because I wanted to be like the other kids. Now she\'s gone, and I wish I could talk '
                    'to my cousins in Guadalajara. If only I had listened to her. Last year I started Spanish classes, '
                    'so I guess that\'s the American part, turning a regret into a plan. But I still feel nostalgic '
                    'when I hear an old Mexican song. And one more thing. I wish my kids would put down their phones '
                    'and call their grandparents. I don\'t want them to miss out on what I missed out on.',
            'qs': [
                ('What do Americans like to say about regret, according to Tom?',
                 'No regrets: everything happens for a reason, and every mistake is a lesson.'),
                ('What is Tom&rsquo;s regret about his grandmother, and what is he doing about it now?',
                 'She spoke Spanish to him, but he answered in English. He wishes he could talk to his cousins, so he '
                 'started Spanish classes last year.'),
                ('What does Tom wish about his own kids?',
                 'That they would put down their phones and call their grandparents.'),
            ],
        },
    ],
    'artifact': {
        'heading': 'Your <span class="accent">Night Train Ticket</span>',
        'title': 'INTERCIT&Eacute;S DE NUIT &mdash; PARIS AUSTERLITZ &rarr; NICE VILLE',
        'subtitle': 'Passenger: Ana Claudia Veraldi &middot; Friday, 20:52',
        'corner': 'Coach 7<br>Berth 34',
        'label_width': '120px',
        'rows': [
            ('Departure', '20:52 from Paris Austerlitz. Arrival in Nice at 08:58.'),
            ('Berth', 'Shared couchette, four people. Bring earplugs.'),
            ('Food', 'There is no dining car on this train. Please bring your own food and water.'),
            ('Wi-Fi', 'Not available on board.'),
            ('Changes', 'This ticket cannot be changed or refunded.'),
        ],
        'comp': [
            ('It is 22:00, you are hungry, and you did not bring any food. Make a wish about the past.',
             '&ldquo;I wish I had brought some food.&rdquo; or &ldquo;If only I had read the ticket!&rdquo;'),
            ('There is no Wi-Fi and you want to send a message home. Make a wish about now.',
             '&ldquo;I wish I could send a message to my family.&rdquo; or &ldquo;I wish there were Wi-Fi.&rdquo;'),
            ('The man in the next berth is snoring very loudly. Make a wish about another person.',
             '&ldquo;I wish he would stop snoring!&rdquo;'),
        ],
    },

    # ------------------------------------------------------------ chapter 5
    'mistakes': [
        ('I wish I can speak French.', 'I wish I could speak French.'),
        ('I wish I didn&rsquo;t eat so much last night.', 'I wish I hadn&rsquo;t eaten so much last night.'),
        ('I wish I would be taller.', 'I wish I were taller.'),
        ('If only I have more time!', 'If only I had more time!'),
    ],
    'quickfire': [
        {'situation': 'You are in a long line at the bank. Make a wish about now.',
         'tips': ['I wish the line were shorter. / I wish I could skip it.',
                  'A wish about now: past simple, were or could.']},
        {'situation': 'You did not bring an umbrella, and now it is raining. Make a wish about the past.',
         'tips': ['I wish I had brought my umbrella.',
                  'A regret about the past: had + past participle.']},
        {'situation': 'Your neighbor plays loud music every night. Make a wish about him.',
         'tips': ['I wish he would turn down the music.',
                  'Another person&rsquo;s behavior: wish + would.']},
        {'situation': 'A friend missed a great concert and is still sad a week later. Give a short piece of advice.',
         'tips': ['Well, no use crying over spilled milk. There will be another one.',
                  'Use one of tonight&rsquo;s expressions.']},
        {'situation': 'Tell me about something you missed out on when you were younger.',
         'tips': ['I missed out on a school trip to Argentina. If only I had gone!',
                  'Missed out on + noun, then if only + had.']},
        {'situation': 'Someone says, &ldquo;I have no regrets at all.&rdquo; Answer honestly.',
         'tips': ['Really? I envy you. I have a few &mdash; but I try not to kick myself.',
                  'No grammar target here. Say the true thing.']},
    ],
    'speaking': [
        ('What is one thing you wish you could change about your life right now?',
         'I wish I had more time to read. I mean, I have books, but no time.'),
        ('Is there anything from your past that you still kick yourself about?',
         'Yes. I wish I had studied English more when I was a teenager. If only I had known how important it would be!'),
        ('What do you wish other people would do more often?',
         'I wish people would listen more and talk less. Especially in meetings with friends.'),
        ('When do you feel nostalgic? Is it a good feeling or a bittersweet one?',
         'When I hear old songs from the nineties. It&rsquo;s bittersweet &mdash; happy and a little sad.'),
    ],
    'building': [
        ('I / wish / I / live / closer to the sea',
         'I wish I lived closer to the sea.'),
        ('if only / I / not / sell / my old bicycle',
         'If only I hadn\'t sold my old bicycle.'),
        ('I / wish / my friends / would / visit / more often',
         'I wish my friends would visit more often.'),
        ('she / tell / me / she / wish / she / take / the trip',
         'She told me she wished she had taken the trip.'),
    ],
    'answerkey_heading': 'Wishes on <span class="accent">One Screen</span>',
    'answerkey_title': 'Reveal the answer key',
    'answerkey': [
        '<strong>wish + past simple</strong> = a wish about NOW: I wish I lived by the sea.',
        '<strong>wish + could</strong> = an ability you want NOW: I wish I could speak French.',
        '<strong>wish + were</strong> = be, for everybody: I wish it were Friday. (was is also common in speech)',
        '<strong>wish + had + past participle</strong> = a regret about the PAST: I wish I had said yes.',
        '<strong>wish + would</strong> = another person or thing: I wish he would stop snoring.',
        'Never <strong>I wish I would</strong> about yourself. Say <strong>I wish I could</strong> or <strong>I wish I were</strong>.',
        '<strong>if only</strong> = the same forms, with more feeling: If only I had known!',
        'And the one that is not grammar: the French say &ldquo;if only&rdquo; and talk about it; Americans '
        'often say &ldquo;no regrets&rdquo; and make a plan. Neither one is wrong &mdash; but it helps to know '
        'which one you are listening to.',
    ],
    'rp_chapter_heading': 'Wishes, <span class="accent">Out Loud</span>',
    'roleplays': [
        {'heading': 'The Night Train <span class="accent">to Nice</span>',
         'scenario': 'You are on the night train to Nice. Julien, a seventy-year-old Frenchman, sits next to you. '
                     'Ask about his trip, tell him one wish about now and one regret about the past, and answer his '
                     'questions.',
         'chips': ['I wish I', 'If only', 'I wish they would']},
        {'heading': 'Camille&rsquo;s <span class="accent">Big No</span>',
         'scenario': 'You meet Camille at a caf&eacute; in Lyon. She tells you about the year in Australia she said '
                     'no to. Listen, tell her a similar story of yours, and help her see the good side.',
         'chips': ['to miss out on', 'to kick yourself', 'the grass is always greener']},
        {'heading': 'Two Minutes, <span class="accent">No Notes</span>',
         'scenario': 'Talk about the road not taken in your own life: one decision you are glad about, one you wish '
                     'you had made differently, and one thing you wish would change in the world.',
         'footer': 'No keywords, no notes, two minutes.'},
    ],
    'wrap_heading': 'Wishes <span class="accent">and Regrets</span>',
    'survival_heading': 'Five Phrases for <span class="accent">Wishes and Regrets</span>',
    'survival': [
        'I wish I had more time.',
        'I wish I could stay a little longer.',
        "I wish I'd known that earlier.",
        'If only I had said yes.',
        'No use crying over spilled milk.',
    ],
    'checklist': [
        'I use wish + past simple or could for wishes about now.',
        'I use wish + had + past participle for regrets about the past.',
        'I use wish + would when I want other people to change.',
        'I use if only for stronger, more emotional wishes.',
        'I know that cultures talk about regret in different ways.',
    ],
    'badge': {
        'name': 'Wish Maker',
        'text': 'Tonight you talked about what you would change, Ana &mdash; now, in the past and in other people '
                '&mdash; with a Frenchwoman from Lyon, an American from Minnesota and a Frenchman on the night train.',
        'next': 'Before That Happened',
    },

    # ------------------------------------------------------------ teacher
    'teacher': {
        'title': '<strong>Abertura (2 min):</strong> Sem saudacao scriptada (REGRA 27A). Va direto: &quot;Tonight, '
                 'wishes and regrets.&quot; Tres usos de wish: AGORA (past simple/could), PASSADO (past perfect) e '
                 'OUTRAS PESSOAS (would). Liga com a 2a e a 3a condicional (aulas 13 e 15): o mesmo passo para tras '
                 'no tempo verbal.',
        'warmup': '<strong>Warm-up + callback (4 min):</strong> CALLBACK da aula 20: ELA reconta algo que alguem disse '
                  'nesta semana em reported speech e usa uma palavra da aula passada (a rumor, to gossip, hearsay, '
                  'firsthand, to exaggerate, straight from the horse&rsquo;s mouth). Responda de verdade. PONTE (REGRA '
                  '27B): &quot;And if you could change one small thing in your life right now?&quot; ZERO correcao. '
                  'Anote se ela usa &quot;I want that...&quot; ou &quot;I would like...&quot; &mdash; volta no '
                  'capitulo 3.',
        'framing': '<strong>Enquadramento (3 min):</strong> Mostre os 3 passos e leia a nota. Plante so a ideia: uma '
                   'palavra, tres trabalhos. A tabela vem no capitulo 3.',
        'hook': '<strong>Pergunta-gatilho (3 min):</strong> Deixe ela opinar sobre o &quot;no regrets&quot;. '
                'Pergunte: &quot;Is it honest, or just polite?&quot; Anote a resposta &mdash; ela volta no listening '
                'do americano.',
        'vocab_trans': '<strong>Transicao vocab (1 min):</strong> Diga: &quot;Twelve words for wishes and regrets. '
                       'Three of them are expressions. Click each card.&quot;',
        'vocab1': '<strong>Vocab reveal 1-6 (6 min):</strong> CCQ nostalgic: &quot;Is it about the past or the '
                  'future? (Passado.) Only sad? (Nao, feliz e um pouco triste.)&quot; CCQ wistful x content: '
                  '&quot;Does a content person want more? (Nao.)&quot; CCQ bittersweet: &quot;One feeling or two? '
                  '(Dois.)&quot; CCQ to envy: &quot;Do you want what the other person has? (Sim.)&quot; Peca um '
                  'exemplo da vida dela em cada card.',
        'vocab2': '<strong>Vocab reveal 7-12 (6 min):</strong> CCQ to long for: &quot;A small want or a big one? '
                  '(Grande, por muito tempo.)&quot; CCQ to miss out on: &quot;Did you enjoy it? (Nao, perdeu a '
                  'chance.)&quot; CCQ to get over: &quot;Is the sad feeling still strong? (Nao, passou.)&quot; CCQ to '
                  'kick yourself: &quot;Are you angry with another person? (Nao, consigo mesma.)&quot; Spilled = '
                  'grafia americana (britanico: spilt).',
        'matching': '<strong>Matching (3 min):</strong> Ana liga cada palavra a definicao em voz alta. Leia a nota: '
                    'wistful e content sao as duas pontas da aula.',
        'pron': '<strong>Pronunciation drill (3 min):</strong> WIST-ful (forca no WIST, o t aparece), '
                'BIT-ter-sweet (o tt americano vira um r rapido: /BIR-er-sweet/), nos-TAL-gic (forca no TAL). Na '
                'frase: &quot;I wish I&rsquo;d known&quot; &mdash; o I&rsquo;d e curtinho, quase /aid-NOUN/. 2 '
                'repeticoes.',
        'gapfill': '<strong>Vocab in context (3 min):</strong> Ana diz a palavra ANTES de clicar. As candidatas estao '
                   'no banco, fora de ordem &mdash; ela ESCOLHE. Clicar de novo fecha (REGRA 27E).',
        'ch3_trans': '<strong>Transicao gramatica (1 min):</strong> Diga: &quot;Now the code. One word, three '
                     'jobs.&quot;',
        'grammar': '<strong>Grammar discovery (8 min):</strong> Leia as 4 frases (toque o audio). Pergunte: &quot;The '
                   'first one is about NOW. Why is spoke in the past?&quot; (Porque e irreal &mdash; como na 2a '
                   'condicional.) &quot;The second is about the PAST. Which tense?&quot; (Past perfect &mdash; como '
                   'na 3a condicional.) &quot;In the third, who do you want to change?&quot; (Outra coisa/pessoa.) So '
                   'entao &quot;Reveal the Rule&quot;. CCQs: &quot;I wish I lived by the sea &mdash; do I live by the '
                   'sea? (Nao.)&quot; &quot;I wish I had said yes &mdash; did I say yes? (Nao.) Can I change it? '
                   '(Nao.)&quot; Alerta: NUNCA &quot;I wish I would&quot; sobre si mesma.',
        'practice': '<strong>Practice (4 min):</strong> Ana diz a forma ORALMENTE antes de clicar. A pista entre '
                    'parenteses diz o verbo e se e agora, passado ou outra pessoa. Itens 3 e 6 sao o passado.',
        'ch4_trans': '<strong>Transicao Many Englishes (1 min):</strong> Diga: &quot;Two French voices and an '
                     'American, on regret.&quot; Avise os sotaques: frances (h mudo, r na garganta, forca na ULTIMA '
                     'silaba, th vira z/s) e americano do Meio-Oeste (r forte, vogais abertas e longas).',
        'dialogue': '<strong>Dialogo (7 min):</strong> Voce e o Julien, frances de 70 anos, no trem noturno para '
                    'Nice. Clique &quot;Next Line&quot; e toque o audio. Nas falas da Ana, peca que ELA fale primeiro. '
                    'Conte com ela os tres tipos de wish do dialogo: I wish I spoke (agora), I wish they would call '
                    '(outra pessoa), if only I had learned (passado). Note o &quot;c&rsquo;est la vie&quot;: o frances '
                    'aceita em voz alta.',
        'dialogue_comp': '<strong>Comprehension (3 min):</strong> Perguntas sobre o JULIEN, nunca sobre a Ana (REGRA '
                         '27F). Ana responde ANTES de revelar.',
        'listening1': '<strong>Listening 1 (5 min):</strong> LEIA AS PERGUNTAS EM VOZ ALTA COM A ANA ANTES de tocar '
                      '&mdash; elas ja estao visiveis. Sotaque FRANCES: h mudo (&quot;I &rsquo;ave&quot;), r na '
                      'garganta, forca no fim das palavras. Toque 2 vezes. No fim: &quot;Is Camille negative, or just '
                      'honest?&quot;',
        'listening2': '<strong>Listening 2 (5 min):</strong> LEIA AS PERGUNTAS COM ELA ANTES de tocar. Sotaque '
                      'AMERICANO do Meio-Oeste: r bem marcado, vogais longas. Toque 2 vezes. Volte a resposta anotada '
                      'no hook: &quot;Tom says no regrets is half true. Do you agree?&quot; Compare: o frances fala do '
                      'arrependimento, o americano faz um plano.',
        'artifact': '<strong>Artefato (5 min):</strong> A passagem do trem noturno, em nome dela. Peca que leia cada '
                    'linha. Depois as 3 tarefas &mdash; uma de cada tipo de wish (passado, agora, outra pessoa). Ela '
                    'responde ANTES de revelar.',
        'ch5_trans': '<strong>Transicao pratica (1 min):</strong> Diga: &quot;Now we train. Errors, quick answers, '
                     'and your own wishes.&quot;',
        'detective': '<strong>Detective (4 min):</strong> Ana corrige ANTES de clicar. Erros: can no lugar de could; '
                     'past simple no lugar de past perfect para o passado; &quot;I wish I would&quot; sobre si mesma; '
                     'if only com presente. Pergunte em cada um: agora, passado ou outra pessoa?',
        'quickfire': '<strong>Quick Fire (6 min):</strong> UMA situacao por tela. Ana responde EM VOZ ALTA antes de '
                     'abrir as dicas. As 3 primeiras cobrem os tres usos; a 6a nao tem alvo gramatical.',
        'speaking': '<strong>Speaking (5 min):</strong> Faca cada pergunta e espere a resposta COMPLETA. Exija pelo '
                    'menos um wish e uma palavra nova por resposta. As respostas modelo sao sugestoes.',
        'building': '<strong>Sentence Building (4 min):</strong> Ana monta a frase completa em voz alta e clica para '
                    'comparar. Item 4: callback da aula 20 &mdash; wish dentro de reported speech (wished + had '
                    'taken). Toggle (REGRA 27E).',
        'answerkey': '<strong>Answer key (2 min):</strong> Abra so no fim, para conferir. A linha 6 e o erro mais '
                     'comum; a ultima e a diferenca cultural &mdash; vale perguntar onde o Brasil fica.',
        'ch6_trans': '<strong>Transicao role-play (1 min):</strong> Diga: &quot;From guided to free. Wishes, three '
                     'times.&quot;',
        'rp1': '<strong>Role-play Guided (4 min):</strong> Voce e o Julien. Conte dos netos e pergunte da viagem dela. '
               'Deixe ELA usar os tres tipos de wish. Corrija SO a forma do verbo depois do wish.',
        'rp2': '<strong>Role-play Semi-free (5 min):</strong> Voce e a Camille, um pouco dramatica e muito aberta. Ela '
               'escuta, conta uma historia parecida e ajuda a ver o lado bom (callback da aula 15: third '
               'conditional). Se travar, ofereca &quot;If you had gone, you would have missed...&quot;.',
        'rp3': '<strong>Free Practice (6 min):</strong> Dois minutos, sem interrupcao. NAO corrija durante. Conte '
               'quantos wish/if only ela usa e diga o numero no fim. Anote &quot;I wish I would&quot; para o '
               'feedback.',
        'ch7_trans': '<strong>Transicao wrap-up (1 min):</strong> Diga: &quot;Let us close. Five phrases to '
                     'keep.&quot;',
        'survival': '<strong>Survival card (3 min):</strong> Toque cada frase e peca que ela repita. Agora, passado, '
                    'if only e uma expressao para seguir em frente.',
        'checklist': '<strong>Checklist (2 min):</strong> Diga: &quot;Click each item if you feel confident.&quot; '
                     'Todos os 5 checks = aula completa e stamp no passaporte.',
        'badge': '<strong>Encerramento (2 min):</strong> Diga: &quot;Now you can talk about what you would change '
                 '&mdash; and you know that not everybody talks about it the same way.&quot; Homework (oralmente, '
                 'opcional): um audio de um minuto com tres desejos &mdash; um sobre agora, um sobre o passado e um '
                 'sobre outra pessoa. Proxima aula: Before That Happened &mdash; past perfect para contar historias '
                 'em camadas.',
    },

    # ------------------------------------------------------------ pre-class
    'pc': {
        'title': 'Wishes & Regrets',
        'desc': 'A Frenchwoman who said no to Australia, an American who lost his grandmother\'s Spanish and a night train to Nice: wish and if only for now, for the past and for other people.',
        'context_paras': [
            'Camille, from Lyon, still remembers the year she said no to a farm in Australia. For years, she '
            '<strong>kicked herself</strong>. <em>I <strong>wish I had said</strong> yes</em>, she says. But today '
            'she is <strong>content</strong>: the grass is always greener on the other side.',
            'Tom, from Minneapolis, feels <strong>nostalgic</strong> when he hears old Mexican songs. His '
            'grandmother spoke Spanish to him, but he answered in English. <em><strong>If only I had '
            'listened</strong> to her!</em> Now he <strong>wishes he could</strong> talk to his cousins, so he is '
            'taking classes.',
            'On the night train to Nice, Ana meets Julien, a Frenchman of seventy. <em>I <strong>wish my '
            'grandchildren would</strong> call more</em>, he says, with a <strong>wistful</strong> smile. Then he '
            'shrugs: <em>c&rsquo;est la vie</em>.',
        ],
        'context_quiz': [
            ('How does Camille feel about Australia today?',
             [('She is still angry and kicks herself every single day.', False),
              ('She is content.', True),
              ('She wants to go to Australia next year with her boyfriend.', False)]),
            ('What does Tom wish he could do?',
             [('Talk to his cousins in Spanish.', True),
              ('Sing old Mexican songs on the radio with his grandmother.', False),
              ('Stop taking Spanish classes.', False)]),
            ('What does Julien want his grandchildren to do?',
             [('Move to Nice and live with him in the same apartment.', False),
              ('Learn French.', False),
              ('Call him more.', True)]),
        ],
        'tip_title': 'One Word, Three Jobs',
        'tip_sub': 'A wish about now, a regret about the past, and a wish about other people.',
        'tip_rows': [
            ('wish + past simple', 'A wish about NOW', 'I wish I <strong>lived</strong> by the sea.'),
            ('wish + could / were', 'An ability or state you want NOW', 'I wish I <strong>could</strong> stay. I wish it <strong>were</strong> Friday.'),
            ('wish + had + participle', 'A regret about the PAST', 'I wish I <strong>had said</strong> yes.'),
            ('wish + would', 'Another person should change', 'I wish he <strong>would call</strong> more.'),
            ('if only', 'The same forms, with more feeling', '<strong>If only</strong> I <strong>had known</strong>!'),
        ],
        'tip_never': 'I wish I can &middot; I wish I would (about yourself) &middot; I wish I didn&rsquo;t go (for the '
                     'past). For yourself now, use could or were. For the past, use had + past participle.',
        'fills': [
            ('I wish I ', 'lived', ' closer to the sea.',
             'live -- one word, a wish about now'),
            ('I wish I ', 'could', ' speak French.',
             'can -- one word, an ability you want now'),
            ('I wish I ', 'had said', ' yes to that trip.',
             'say -- two words, a regret about the past'),
            ('I wish my neighbor ', 'would stop', ' playing loud music.',
             'stop -- two words, another person'),
            ('If only I ', 'had listened', ' to my grandmother.',
             'listen -- two words, the past'),
            ('Old photos always make me feel ', 'nostalgic', '.',
             'one word -- happy and a little sad about the past'),
        ],
        'order_intro': 'Ana meets Julien on the night train to Nice. Put the conversation in order.',
        'order': [
            'Excuse me, is this seat free? I wish I spoke English better.',
            'Your English is great! Are you going to Nice too?',
            'Yes, to see my grandchildren. I wish they lived closer.',
            'That must be hard. Do they call you?',
            'Not enough. I wish they would call more.',
            'If only I had learned French. I would understand you better.',
        ],
        'quiz': [
            ('You did not study for the test, and you failed. You say:',
             [('"I wish I studied for the test."', False),
              ('"I wish I had studied for the test."', True),
              ('"I wish I would study for the test that I took yesterday morning."', False)]),
            ('You want to speak Italian, but you cannot. You say:',
             [('"I wish I can speak Italian."', False),
              ('"I wish I would speak Italian much better than I do now."', False),
              ('"I wish I could speak Italian."', True)]),
            ('Your friend never answers your messages. You say:',
             [('"I wish she would answer my messages."', True),
              ('"I wish she answers my messages."', False),
              ('"I wish she had answered my messages tomorrow."', False)]),
            ('A feeling that is happy and sad at the same time is:',
             [('content, which means happy with what you have', False),
              ('bittersweet', True),
              ('wistful', False)]),
        ],
        'think': 'Record one or two minutes about wishes and regrets: one thing you wish were different now, one '
                 'thing you wish you had done differently in the past, and one thing you wish other people would '
                 'do. Use if only at least once and one of tonight&rsquo;s expressions.',
    },

    'complementary': [
        {'slot': 'series', 'icon': 'film', 'type': 'Film',
         'title': 'Midnight in Paris (2011) &mdash; official trailer',
         'desc': 'An American writer in Paris wishes he lived in the 1920s &mdash; and one night, at midnight, he '
                 'gets his wish. A light, funny film about nostalgia and the grass that is always greener.',
         'tip': 'watch the trailer twice and write down every wish you hear. Is it about now, the past or another person?',
         'url': 'https://www.youtube.com/watch?v=FAfR8omt-CY', 'cta': 'Watch on YouTube'},
        {'slot': 'podcast', 'icon': 'podcast', 'type': 'Podcast',
         'title': 'Next Big Idea Club &mdash; Daniel Pink Has Regrets, and So Should You',
         'desc': 'The author of The Power of Regret talks about the four kinds of regret that people all over the '
                 'world share, and how to use them to make better choices.',
         'tip': 'listen for I wish, if only and should have. Which kind of regret do you recognize in your own life?',
         'url': 'https://nextbigideaclub.com/magazine/daniel-pink-regrets-podcast/33203/',
         'cta': 'Listen on Next Big Idea Club'},
        {'slot': 'youtube', 'icon': 'video', 'type': 'Talk',
         'title': 'Don&rsquo;t regret regret &mdash; Kathryn Schulz, TED',
         'desc': 'A short, funny talk about why regret is not the enemy &mdash; and why &ldquo;no regrets&rdquo; '
                 'may not be the best way to live.',
         'tip': 'turn on English subtitles and compare her ideas with Camille and Tom from the lesson.',
         'url': 'https://www.ted.com/talks/kathryn_schulz_don_t_regret_regret', 'cta': 'Watch on TED'},
    ],
}
