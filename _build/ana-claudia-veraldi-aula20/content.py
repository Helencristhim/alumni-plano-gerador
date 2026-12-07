# -*- coding: utf-8 -*-
"""Aula 20 -- Telling It Like It Was (reported speech).

Modelo LEITURA (aula PAR, REGRA 29): ic-reading + gist + true/false.
Sotaques (CURRICULO V3, linha 20 do hub): italiano (listening 1 e dialogo -- italiana no
listening, italiano no dialogo) + australiano (listening 2).
Callback da aula 19: small talk, off-limits, to pry, common ground, a lull, to break the ice...
Veiculo: HISTORIAS RECONTADAS -- o cappuccino depois do almoco num cafe de Bolonha, a trilha
"a bit wet" nas Blue Mountains, o convite da Paola para Paraty. Nao usa as cachorras, a casa,
a cidade pequena nem a mudanca de SP (REGRA DO FATO UNICO).
Eixo intercultural: COMO cada cultura reconta -- o italiano ENCENA a fala (palavras exatas,
voz, maos); o australiano MINIMIZA ("not too bad" = desastre). Saber o estilo de quem reconta
e parte de entender o que de fato foi dito.
Vocab de aulas anteriores que NAO pode voltar como novo: to rephrase, filler words, the gist,
word gets around, chatty, nosy, small talk, to pry.
"""

LESSON = {
    'n': 20,
    'model': 'reading',
    'menu_title': 'Telling It Like It Was',
    'menu_desc': 'A cappuccino after lunch in Bologna, a bushwalk that was only a bit wet and a friend who found a '
                 'house by the sea. Tonight, how to tell someone what somebody else said -- and what changes on the way',
    'grammar_point': 'reported speech: say vs tell, backshift, reported questions and reported instructions',
    'chapter_tag': 'Stories Retold',
    'title_html': 'Telling It <span class="accent">Like It Was</span>',
    'title_sub': 'Every story changes a little when you retell it. English has a code for retelling it well.',
    'phases': ['First Words', 'The Words of Your World', 'The Story', 'The Code',
               'Practice', 'Your Turn', 'Wrap-Up'],
    'imgs': {
        'hero': 'https://images.unsplash.com/photo-1516483638261-f4dbaf036963?w=1400&q=80',
        'warmup': 'https://images.unsplash.com/photo-1444723121867-7a241cacace9?w=1400&q=80',
        'vocab': 'https://images.unsplash.com/photo-1455390582262-044cdead277a?w=1400&q=80',
        'ch3': 'https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=1400&q=80',
        'ch4': 'https://images.unsplash.com/photo-1519677100203-a0e668c92439?w=1400&q=80',
        'ch5': 'https://images.unsplash.com/photo-1526778548025-fa2f459cd5c1?w=1400&q=80',
        'ch6': 'https://images.unsplash.com/photo-1553531384-cc64ac80f931?w=1400&q=80',
        'ch7': 'https://images.unsplash.com/photo-1416879595882-3373a0480b5b?w=1400&q=80',
        'card': 'https://images.unsplash.com/photo-1516483638261-f4dbaf036963?w=600&q=80',
    },

    # ------------------------------------------------------------ chapter 1
    'warmup': {
        'heading': 'Last Time, <span class="accent">Small Talk</span>',
        'callback': 'Ask me one small-talk question that is safe where you live, and use one word from last week: '
                    'off-limits, to pry, common ground, a lull, to break the ice, to keep the ball rolling.',
        'question': 'Then: what is the most interesting thing that somebody told you this week?',
    },
    'framing': {
        'heading': 'Every Story <span class="accent">Changes on the Way</span>',
        'steps': [('The Words', 'a rumor, hearsay, firsthand, to exaggerate...'),
                  ('The Story', 'a text about stories that change when people retell them'),
                  ('The Code', 'said, told, asked &mdash; and one step back in time')],
        'note': '<strong>"I am tired."</strong> That is what she said. <strong>She said she was tired.</strong> '
                'That is how you tell it later. The words are almost the same, but the verb took one step back.',
    },
    'hook': {
        'label': 'One Story',
        'heading': 'Who Told You <span class="accent">That?</span>',
        'line1': 'We hear most of our news from other people: a friend, a neighbor, an aunt on the phone.',
        'line2': 'Think of a story somebody told you recently. Who told you, and do you believe all of it?',
    },

    # ------------------------------------------------------------ chapter 2
    'vocab_heading': 'Words for <span class="accent">Stories Retold</span>',
    'vocab_sub': 'Twelve words &mdash; nine plain, three expressions',
    'vocab': [
        {'word': 'A rumor', 'icon': 'message',
         'def': 'A story that people pass around, which may not be true',
         'ex': 'There is a rumor that the old cinema will open again.',
         'match': 'a story people pass around that may not be true'},
        {'word': 'To gossip', 'icon': 'users',
         'def': 'To talk about other people&rsquo;s private lives',
         'ex': 'My aunts love to gossip after Sunday lunch.',
         'match': 'to talk about other people&rsquo;s private lives'},
        {'word': 'Hearsay', 'icon': 'help',
         'def': 'Information that you heard from other people, not something you saw yourself',
         'ex': 'That is just hearsay. Nobody really knows what happened.',
         'match': 'information you heard from others, not saw yourself'},
        {'word': 'Firsthand', 'icon': 'eye',
         'def': 'Directly from the person who saw it or did it',
         'ex': 'I heard the story firsthand, from the woman who was there.',
         'match': 'directly from the person who saw it or did it'},
        {'word': 'To quote', 'icon': 'mic',
         'def': 'To repeat somebody&rsquo;s exact words',
         'ex': 'Can I quote you on that?',
         'match': 'to repeat somebody&rsquo;s exact words'},
        {'word': 'To exaggerate', 'icon': 'trending',
         'def': 'To make something sound bigger or worse than it really was',
         'ex': 'He said the fish was two meters long, but he always exaggerates.',
         'match': 'to make something sound bigger than it really was'},
        {'word': 'To leave something out', 'icon': 'layers',
         'def': 'To not include one part of a story or a list',
         'ex': 'She told me about the party, but she left out the best part.',
         'match': 'to not include one part of a story'},
        {'word': 'To misquote', 'icon': 'alert',
         'def': 'To repeat somebody&rsquo;s words in the wrong way',
         'ex': 'The newspaper misquoted the mayor, and he was furious.',
         'match': 'to repeat somebody&rsquo;s words in the wrong way'},
        {'word': 'To twist somebody\'s words', 'icon': 'refresh',
         'def': 'To change the meaning of what somebody said',
         'ex': 'I never said I hated the city. Please don\'t twist my words.',
         'match': 'to change the meaning of what somebody said'},
        {'word': 'Straight from the horse\'s mouth', 'icon': 'key', 'expr': True,
         'def': 'From the person who knows best, usually the person in the story',
         'ex': 'Paola is moving to Lisbon. I heard it straight from the horse\'s mouth.',
         'match': 'from the person who knows best'},
        {'word': 'To take something with a pinch of salt', 'icon': 'scale', 'expr': True,
         'def': 'To not completely believe something',
         'ex': 'He tells great stories, but take them with a pinch of salt.',
         'match': 'to not completely believe something'},
        {'word': 'To put words in somebody\'s mouth', 'icon': 'lock', 'expr': True,
         'def': 'To say that somebody said something that they did not say',
         'ex': 'I didn\'t say that! Please don\'t put words in my mouth.',
         'match': 'to say somebody said something they did not say'},
    ],
    'vocabnote': 'Three of tonight&rsquo;s words are whole expressions: <strong>straight from the horse&rsquo;s '
                 'mouth</strong>, <strong>to take something with a pinch of salt</strong> and <strong>to put words in '
                 'somebody&rsquo;s mouth</strong>. And notice <strong>hearsay</strong>: it is hear + say, one word, '
                 'with the stress on HEAR.',
    'pron': [
        'Hearsay',
        'Exaggerate',
        'Firsthand',
        'She told me she had found a little house by the sea.',
    ],
    'gapfill': [
        ('"There is ', 'a rumor', ' that the old cinema will open again."'),
        ('"My aunts love to ', 'gossip', ' after Sunday lunch."'),
        ('"That is just ', 'hearsay', '. Nobody really knows what happened."'),
        ('"I heard the story ', 'firsthand', ', from the woman who was there."'),
        ('"Can I ', 'quote', ' you on that?"'),
        ('"Paola is moving to Lisbon. I heard it ', 'straight from the horse\'s mouth', '."'),
    ],

    # ------------------------------------------------------------ chapter 3 (The Story)
    'ch3': {
        'heading': 'Stories That <span class="accent">Change on the Way</span>',
        'sub': 'A short text, then an Italian woman and an Australian man retell what happened',
    },
    'reading': {
        'heading': 'The Story That <span class="accent">Traveled</span>',
        'rtitle': 'Telling It Like It Was',
        'paras': [
            'In the 1930s, the British psychologist Frederic Bartlett did a famous experiment. He '
            '<strong>told</strong> people an unusual old story and <strong>asked</strong> them <strong>to retell'
            '</strong> it to the next person in a chain. Many of them were sure that they <strong>had remembered'
            '</strong> it well. But by the end of the chain, the story was very different. People '
            '<strong>had left out</strong> the strange parts and added details that felt normal to them.',
            'Children all over the world play the same game. One child whispers a sentence to the next, and the '
            'last child <strong>says</strong> it out loud. In the United States it is called Telephone, in Britain '
            'it has another name, and in Brazil it has its own name too. Everybody laughs, because the last '
            'sentence is never the first one.',
            'Cultures also retell in different styles. When many Italians tell you what somebody '
            '<strong>said</strong>, they perform it: the exact words, the voice, the hands. Many Australians do the '
            'opposite and play it down. If an Australian friend <strong>tells</strong> you that a trip '
            '<strong>was</strong> a bit difficult, it may have been a small disaster. Neither style is wrong, but '
            'if you know the style, you hear the story better.',
            'So when somebody <strong>tells</strong> you what somebody else <strong>said</strong>, ask two '
            'questions: <em>did they hear it firsthand?</em> and <em>how much did it change on the way?</em>',
        ],
        'gist_prompt': 'Read once, quickly. Which title fits the whole text best?',
        'gist_choices': [
            ('A famous British experiment about memory, children and telephones in the 1930s', False),
            ('Stories change when people retell them, and every culture retells in its own way', True),
            ('Why Italians are better storytellers than Australians', False),
        ],
        'tf': [
            ('In Bartlett&rsquo;s experiment, the story stayed almost the same until the end of the chain.', 'f',
             'By the end of the chain, the story was very different.'),
            ('People left out the strange parts of the story and added normal details.', 't',
             'They added details that felt normal to them.'),
            ('The text says the children&rsquo;s game only exists in the United States.', 'f',
             'Children all over the world play it, with a different name in each country.'),
            ('According to the text, many Australians play a story down when they retell it.', 't',
             'A bit difficult may have been a small disaster.'),
            ('In He asked them to retell it, Bartlett&rsquo;s original words were a question.', 'f',
             'They were an instruction: Retell it. That is why we use asked + to.'),
        ],
    },
    'listenings': [
        {
            'file': 'a20_listening_chiara.mp3',
            'voice': 'italian_f',
            'label': 'Listening 1 &middot; Italy',
            'title': 'A Cappuccino <span class="accent">at Two O&rsquo;Clock</span>',
            'blurb': 'An Italian woman retells a conversation in her cafe in Bologna. Sound first &mdash; no text.',
            'text': 'My name is Chiara, and I have a small cafe in Bologna. Last summer an Australian tourist came '
                    'in at two o\'clock, right after lunch, and asked for a cappuccino. My grandmother, who works '
                    'with me, looked at me in horror. She told me that nobody drinks cappuccino after eleven. I '
                    'said that he was a tourist and that it didn\'t matter. Then she asked him if he had eaten '
                    'lunch. He said he had just had a big plate of lasagna. My grandmother told him that milk '
                    'after lasagna was a terrible idea, and she offered him an espresso instead. He laughed and '
                    'said he would try it. The next day he came back and told us that he had told the whole story '
                    'to his friends at the hotel. But in his version, my grandmother had shouted at him and thrown '
                    'him out! That is not what happened. She only raised her eyebrows. I told him he was '
                    'exaggerating, and he said that a good story always needs a little drama.',
            'qs': [
                ('What did Chiara&rsquo;s grandmother tell her about cappuccino?',
                 'She told her that nobody drinks cappuccino after eleven.'),
                ('What did the grandmother ask the tourist, and what did he say?',
                 'She asked him if he had eaten lunch. He said he had just had a big plate of lasagna.'),
                ('How was the tourist&rsquo;s version of the story different?',
                 'In his version, the grandmother had shouted at him and thrown him out. She only raised her eyebrows.'),
            ],
        },
        {
            'file': 'a20_listening_jake.mp3',
            'voice': 'aussie_m',
            'label': 'Listening 2 &middot; Australia',
            'title': 'The Track Was <span class="accent">a Bit Wet</span>',
            'blurb': 'An Australian man retells what a park ranger told him. Sound first &mdash; no text.',
            'text': 'I\'m Jake, from Sydney. A couple of years ago I went bushwalking in the Blue Mountains with my '
                    'brother. At the start of the track, a ranger stopped us. She asked us where we were going, '
                    'and I told her we were walking to the waterfall. She said the track was a bit wet. That\'s '
                    'all she said: a bit wet. She asked if we had enough water, and she told us not to leave the '
                    'track. Well, a bit wet meant that half the path had washed away. We spent three hours '
                    'climbing over rocks in the mud. When we finally got back, the ranger asked how it was. My '
                    'brother said it was not too bad. That\'s very Australian: we say not too bad when something '
                    'was a disaster. So if an Australian tells you that something is a bit of a problem, take it '
                    'with a pinch of salt. It might be a very big problem.',
            'qs': [
                ('What did the ranger ask them, and what did Jake tell her?',
                 'She asked them where they were going. Jake told her they were walking to the waterfall.'),
                ('What did the ranger say about the track, and what did she tell them not to do?',
                 'She said it was a bit wet, and she told them not to leave the track.'),
                ('What did Jake&rsquo;s brother say at the end, and what did it really mean?',
                 'He said it was not too bad. It really meant that it was a disaster.'),
            ],
        },
    ],

    # ------------------------------------------------------------ chapter 4 (The Code)
    'ch4': {
        'heading': 'What She Said, <span class="accent">and How You Tell It</span>',
        'sub': 'said &middot; told &middot; asked &mdash; and one step back in time',
    },
    'grammar': {
        'heading': 'One Step <span class="accent">Back in Time</span>',
        'examples': [
            '"I am tired." &rarr; She <span style="color:#c2410c;font-weight:700">said</span> she '
            '<span style="color:#c2410c;font-weight:700">was</span> tired.',
            '"We will be late." &rarr; He <span style="color:#1d4ed8;font-weight:700">told me</span> they '
            '<span style="color:#1d4ed8;font-weight:700">would</span> be late.',
            '"Do you have water?" &rarr; She <span style="color:#7c3aed;font-weight:700">asked if</span> we '
            '<span style="color:#7c3aed;font-weight:700">had</span> water.',
            '"Don\'t leave the track." &rarr; She <span style="color:#15803d;font-weight:700">told us not to '
            'leave</span> the track.',
        ],
        'prompt': 'Compare each pair. What happens to the verb when we retell it? Why is it said in one sentence '
                  'and told me in another? And what happens to the question and to the instruction?',
        'rule_rows': [
            ('say / tell', 'Say something. Tell SOMEBODY something.',
             'She <strong>said</strong> she was tired. She <strong>told me</strong> she was tired.'),
            ('one step back', 'am / is &rarr; was &middot; will &rarr; would &middot; can &rarr; could',
             '"I can come." &rarr; He said he <strong>could</strong> come.'),
            ('further back', 'past simple / present perfect &rarr; past perfect',
             '"I have found a house." &rarr; She said she <strong>had found</strong> a house.'),
            ('yes / no questions', 'asked + if, then normal word order (no do, no inversion)',
             'She asked <strong>if we had</strong> water.'),
            ('wh- questions', 'asked + where / what / why, then normal word order',
             'She asked <strong>where we were</strong> going.'),
            ('instructions', 'told + person + (not) to + verb',
             'She told us <strong>not to leave</strong> the track.'),
        ],
        'oneliner': 'Say something, tell somebody. Take the verb one step back. A reported question is not a question anymore.',
    },
    'practice_heading': 'Tell It <span class="accent">Later</span>',
    'practice_fill': [
        ('"I am tired." &rarr; She said she ', 'was', ' tired.'),
        ('"We will call you." &rarr; They told me they ', 'would', ' call me.'),
        ('"I have found a house." &rarr; Paola said she ', 'had found', ' a house.'),
        ('"Do you have enough water?" &rarr; The ranger asked ', 'if', ' we had enough water.'),
        ('"Don\'t leave the track." &rarr; She told us ', 'not to leave', ' the track.'),
        ('"The cafe closes at six." &rarr; She ', 'told', ' me that the cafe closed at six. (say or tell?)'),
    ],
    'dialogue': {
        'heading': 'What Paola <span class="accent">Said</span>',
        'guest_name': 'Luca',
        'guest_key': 'luca',
        'guest_voice': 'italian_m',
        'lines': [
            ('luca', 'Ana! I just talked to Paola on the phone. You will not believe what she told me.'),
            ('ana', 'Is this <span class="vocab-highlight">gossip</span>, or did she tell you <span class="vocab-highlight">firsthand</span>?'),
            ('luca', 'Firsthand! She said she had found a little house by the sea, and she asked me if we wanted to come.'),
            ('ana', 'Really? Last month she said she was too busy to travel.'),
            ('luca', 'She told me she had changed her mind. She said she needed a break, and she asked if you could drive.'),
            ('ana', 'Me? I hope you didn&rsquo;t tell her I was a good driver. That would be <span class="vocab-highlight">exaggerating</span>!'),
            ('luca', 'I only said that you knew the road. I promise I did not <span class="vocab-highlight">put words in your mouth</span>.'),
            ('ana', 'Okay. Tell her I will think about it, and ask her what the dates are.'),
        ],
        'comp': [
            ('What did Paola tell Luca that she had found?',
             'A little house by the sea.'),
            ('Why did Paola change her mind about traveling, according to Luca?',
             'She said she needed a break.'),
            ('What did Luca tell Paola about Ana?',
             'Only that Ana knew the road. He did not say she was a good driver.'),
        ],
    },
    'artifact': {
        'heading': 'A Voicemail <span class="accent">From Matera</span>',
        'title': 'VOICEMAIL &mdash; GIORGIO, CASA DEI SASSI B&amp;B, MATERA',
        'subtitle': 'For: Ana Claudia Veraldi &middot; received today 09:14',
        'corner': 'Duration<br>0:48',
        'label_width': '110px',
        'rows': [
            ('Arrival', '&ldquo;Your room won&rsquo;t be ready until three o&rsquo;clock.&rdquo;'),
            ('Parking', '&ldquo;You can&rsquo;t park in the old town.&rdquo;'),
            ('Question', '&ldquo;Are you coming by car or by train?&rdquo;'),
            ('Request', '&ldquo;Please call me when you arrive at the station.&rdquo;'),
            ('Dinner', '&ldquo;I have booked a table for you at my cousin&rsquo;s restaurant.&rdquo;'),
        ],
        'comp': [
            ('Your friend asks: What did Giorgio say about the room? Report it.',
             '"He said that our room wouldn\'t be ready until three o\'clock."'),
            ('Report Giorgio&rsquo;s question.',
             '"He asked if we were coming by car or by train."'),
            ('Report his request and the dinner message.',
             '"He told us to call him when we arrived at the station, and he said he had booked a table at his cousin\'s restaurant."'),
        ],
    },

    # ------------------------------------------------------------ chapter 5
    'mistakes': [
        ('She said me that she was tired.', 'She told me that she was tired.'),
        ('He asked me where was I going.', 'He asked me where I was going.'),
        ('She told us don\'t leave the track.', 'She told us not to leave the track.'),
        ('The ranger asked if did we have water.', 'The ranger asked if we had water.'),
    ],
    'quickfire': [
        {'situation': 'Your friend said: &ldquo;I am moving to Lisbon.&rdquo; Tell me what she said.',
         'tips': ['She said she was moving to Lisbon.',
                  'One step back: am moving &rarr; was moving.']},
        {'situation': 'Your neighbor asked you: &ldquo;Do you like living here?&rdquo; Report his question.',
         'tips': ['He asked me if I liked living here.',
                  'asked + if, and no do.']},
        {'situation': 'The doctor said to you: &ldquo;Don&rsquo;t drink coffee after six.&rdquo; Report it.',
         'tips': ['The doctor told me not to drink coffee after six.',
                  'told + person + not to + verb.']},
        {'situation': 'A friend asked you: &ldquo;Where did you buy that table?&rdquo; Report her question.',
         'tips': ['She asked me where I had bought that table.',
                  'Normal word order after where: where I had bought.']},
        {'situation': 'Somebody says you said something that you did not say. React politely but clearly.',
         'tips': ['Sorry, I don&rsquo;t think I said that. Please don&rsquo;t put words in my mouth.',
                  'Callback from lesson 14: polite and direct at the same time.']},
        {'situation': 'Tell me about a rumor you heard once that was not true.',
         'tips': ['Somebody told me that the bakery was closing, but it was only hearsay.',
                  'This one has no grammar target. Say the true thing.']},
    ],
    'speaking': [
        ('What is the best piece of advice that somebody gave you? What exactly did they say?',
         'My father told me never to sign anything without reading it. He said it would save me a lot of trouble.'),
        ('Do you know somebody who always exaggerates when they tell a story?',
         'Yes, my uncle. He said he had caught a fish that was two meters long. We take his stories with a pinch of salt.'),
        ('When you hear news, do you prefer to hear it firsthand?',
         'Yes. Hearsay changes too much on the way. I prefer to hear it straight from the horse&rsquo;s mouth.'),
        ('Do people in your family gossip? What do they gossip about?',
         'A little. My aunts always ask who is getting married and who has moved away.'),
    ],
    'building': [
        ('Chiara / grandmother / tell / her / nobody / drink / cappuccino / after eleven',
         'Chiara\'s grandmother told her that nobody drank cappuccino after eleven.'),
        ('the ranger / ask / Jake / where / they / go',
         'The ranger asked Jake where they were going.'),
        ('Paola / say / she / find / a little house / by the sea',
         'Paola said she had found a little house by the sea.'),
        ('the ranger / tell / them / not / leave / the track',
         'The ranger told them not to leave the track.'),
    ],
    'answerkey_heading': 'Retelling in <span class="accent">Eight Lines</span>',
    'answerkey_title': 'Reveal the answer key',
    'answerkey': [
        '<strong>say</strong> something; <strong>tell</strong> somebody something: she <strong>told me</strong>, never she said me.',
        'One step back: am / is &rarr; <strong>was</strong>, will &rarr; <strong>would</strong>, can &rarr; <strong>could</strong>.',
        'Further back: found / have found &rarr; <strong>had found</strong>.',
        'Yes / no questions: asked <strong>if</strong> + normal word order: she asked if we had water.',
        'Wh- questions: asked <strong>where we were</strong> going, never where were we going.',
        'Instructions: told us <strong>(not) to</strong> + verb: she told us not to leave the track.',
        'Time words move too: tomorrow &rarr; the next day, today &rarr; that day, here &rarr; there.',
        'And the one that is not grammar: an Italian may perform the story, an Australian may play it down. Know the style before you judge the story.',
    ],
    'rp_chapter_heading': 'Stories Retold, <span class="accent">Out Loud</span>',
    'roleplays': [
        {'heading': 'What Paola <span class="accent">Said</span>',
         'scenario': 'Luca has to leave, and now Paola calls YOU. Then call Luca back and tell him everything she '
                     'said and asked: the house, the dates, and who will drive.',
         'chips': ['She said that', 'She asked if', 'She told me to']},
        {'heading': 'The Voicemail <span class="accent">From Matera</span>',
         'scenario': 'Your friend is traveling with you to Matera, but she did not hear Giorgio&rsquo;s voicemail. '
                     'Tell her what he said, what he asked and what he wants you to do.',
         'chips': ['He said our room', 'He asked if we', 'He told us to']},
        {'heading': 'Two Minutes, <span class="accent">No Notes</span>',
         'scenario': 'Retell a conversation that you remember well: a funny one, a strange one or an important '
                     'one. Tell me who said what, and what they asked you.',
         'footer': 'No keywords, no notes, two minutes.'},
    ],
    'wrap_heading': 'What Did <span class="accent">They Say?</span>',
    'survival_heading': 'Five Phrases for <span class="accent">Retelling</span>',
    'survival': [
        'She told me she was moving to Lisbon.',
        'He asked me if I had eaten lunch.',
        'They told us not to leave the track.',
        'I heard it straight from the horse\'s mouth.',
        'Please don\'t put words in my mouth.',
    ],
    'checklist': [
        'I use said for something and told for somebody: she told me.',
        'I take the verb one step back when I retell: is &rarr; was, will &rarr; would.',
        'I report questions with asked if and asked where, in normal word order.',
        'I report instructions with told somebody (not) to.',
        'I know the words: a rumor, hearsay, firsthand, to exaggerate, to take something with a pinch of salt.',
    ],
    'badge': {
        'name': 'Faithful Storyteller',
        'text': 'Tonight you retold other people&rsquo;s words, Ana &mdash; what they said, what they asked and '
                'what they wanted, without putting words in their mouths.',
        'next': 'Wishes &amp; Regrets',
    },

    # ------------------------------------------------------------ teacher
    'teacher': {
        'title': '<strong>Abertura (2 min):</strong> Sem saudacao scriptada (REGRA 27A). Va direto: &quot;Tonight, '
                 'stories retold.&quot; Gramatica: reported speech (say vs tell, backshift, perguntas e instrucoes '
                 'reportadas). Veiculo: historias que outras pessoas contaram &mdash; nao a casa, nem a mudanca, nem '
                 'as cachorras (REGRA DO FATO UNICO).',
        'warmup': '<strong>Warm-up + callback (4 min):</strong> CALLBACK da aula 19: ELA faz UMA pergunta de small '
                  'talk segura onde ela mora e usa uma palavra da aula passada (off-limits, to pry, common ground, a '
                  'lull, to break the ice, to keep the ball rolling). Responda de verdade. PONTE (REGRA 27B): '
                  '&quot;Small talk is what people say. Tonight, how you tell it later.&quot; e a pergunta do slide. '
                  'ZERO correcao. Anote se ela diz &quot;she said me&quot; ou &quot;he asked where was I&quot;.',
        'framing': '<strong>Enquadramento (3 min):</strong> Mostre os 3 passos e leia a nota: a frase original e a '
                   'mesma frase recontada. So plante a ideia do &quot;one step back&quot; &mdash; a regra vem no '
                   'capitulo 4.',
        'hook': '<strong>Pergunta-gatilho (3 min):</strong> Deixe ela contar uma historia que alguem contou a ela. '
                'NAO corrija. Anote 1-2 frases exatas com said/told/asked: elas voltam corrigidas no capitulo 4 e no '
                'role-play 3.',
        'vocab_trans': '<strong>Transicao vocab (1 min):</strong> Diga: &quot;Twelve words for stories that travel. '
                       'Three of them are expressions. Click each card.&quot;',
        'vocab1': '<strong>Vocab reveal 1-6 (6 min):</strong> CCQ a rumor: &quot;Is it always true? (Nao.)&quot; CCQ '
                  'hearsay: &quot;Did you see it yourself? (Nao, ouviu de alguem.)&quot; CCQ firsthand: &quot;Was the '
                  'person there? (Sim.)&quot; CCQ to quote: &quot;Do you change the words? (Nao, sao as palavras '
                  'exatas.)&quot; CCQ to exaggerate: &quot;Is the story bigger or smaller than the truth? '
                  '(Maior.)&quot; Peca um exemplo da vida dela em cada card.',
        'vocab2': '<strong>Vocab reveal 7-12 (6 min):</strong> CCQ to leave something out: &quot;Is the part in the '
                  'story? (Nao.)&quot; CCQ to misquote: &quot;Are the words correct? (Nao.)&quot; CCQ to twist '
                  'somebody&apos;s words: &quot;Is the meaning the same? (Nao.)&quot; CCQ straight from the '
                  'horse&apos;s mouth: &quot;Is it hearsay? (Nao, vem da propria pessoa.)&quot; CCQ a pinch of salt: '
                  '&quot;Do you believe 100%? (Nao.)&quot; CCQ put words in my mouth: &quot;Did I say it? (Nao.)&quot;',
        'matching': '<strong>Matching (3 min):</strong> Ana liga cada palavra a definicao em voz alta. Leia a nota: '
                    'HEAR-say, uma palavra so, forca no HEAR.',
        'pron': '<strong>Pronunciation drill (3 min):</strong> HEAR-say (forca no HEAR), ig-ZA-ge-rate (o x soa /gz/ '
                'e a forca cai no ZA &mdash; nao &quot;ex-a-ge-RATE&quot;), FIRST-hand (forca no FIRST). Na frase: '
                '&quot;She told me she had found&quot; &mdash; o had quase some (/shed/ found). 2 repeticoes.',
        'gapfill': '<strong>Vocab in context (3 min):</strong> Ana diz a palavra ANTES de clicar. As candidatas '
                   'estao no banco, fora de ordem &mdash; ela ESCOLHE. Clicar de novo fecha (REGRA 27E).',
        'ch3_trans': '<strong>Transicao leitura (1 min):</strong> Diga: &quot;A short text about stories that '
                     'change, and then two people who retell one.&quot;',
        'reading': '<strong>Leitura + gist (6 min):</strong> Primeira leitura RAPIDA (90 segundos) so para a ideia '
                   'central, depois o gist. Segunda leitura com calma. Pergunte: &quot;Which style is more Brazilian: '
                   'the Italian one or the Australian one?&quot; (O paragrafo 3 compara os dois.)',
        'tf': '<strong>True or False (4 min):</strong> Ana decide e JUSTIFICA com o texto antes de revelar. A 5a e a '
              'regra escondida no texto (instrucao reportada = asked/told + to) &mdash; destaque, mas explique so no '
              'capitulo 4.',
        'listening1': '<strong>Listening 1 (5 min):</strong> LEIA AS PERGUNTAS EM VOZ ALTA COM A ANA ANTES de tocar '
                      '&mdash; elas ja estao visiveis. Sotaque ITALIANO: vogal no fim das palavras (&quot;big-a '
                      'plate&quot;), r vibrado, h mudo (&quot;horror&quot; vira &quot;orror&quot;), ritmo cantado. '
                      'Toque 2 vezes. No fim: &quot;Who exaggerated: the tourist or the grandmother?&quot;',
        'listening2': '<strong>Listening 2 (5 min):</strong> LEIA AS PERGUNTAS COM ELA ANTES de tocar. Sotaque '
                      'AUSTRALIANO: &quot;day&quot; soa quase &quot;die&quot;, r final nao soa, a frase sobe no fim '
                      'mesmo quando nao e pergunta. Toque 2 vezes. Pergunte: &quot;What did not too bad really '
                      'mean?&quot;',
        'ch4_trans': '<strong>Transicao gramatica (1 min):</strong> Diga: &quot;Now the code. How do you tell somebody '
                     'what somebody else said?&quot;',
        'grammar': '<strong>Grammar discovery (8 min):</strong> Leia os 4 pares (toque o audio). Pergunte: &quot;What '
                   'happens to the verb? Why said here and told me there? What happened to the question?&quot; Espere '
                   'ela perceber o passo para tras (am &rarr; was, will &rarr; would). So entao &quot;Reveal the '
                   'Rule&quot;. CCQs: &quot;Can I say she said me? (Nao, told me.)&quot; &quot;She asked if we had '
                   'water &mdash; is this sentence a question? (Nao, e uma afirmacao.)&quot; &quot;She told us not to '
                   'leave &mdash; was it a question or an instruction? (Instrucao.)&quot; Volte as frases anotadas no '
                   'hook.',
        'practice': '<strong>Practice (4 min):</strong> Ana diz a resposta ORALMENTE antes de clicar. O item 6 e '
                    'say ou tell: tem &quot;me&quot; depois, entao told.',
        'dialogue': '<strong>Dialogo (7 min):</strong> Voce e o Luca, um amigo italiano. Clique &quot;Next Line&quot; '
                    'e toque o audio. Nas falas da Ana, peca que ELA fale primeiro. PRAGMATICA: a primeira coisa que '
                    'ela pergunta e de onde veio a noticia (gossip ou firsthand?) &mdash; checar a fonte e normal e '
                    'educado. Pergunte: &quot;Do you usually ask where a story came from?&quot;',
        'dialogue_comp': '<strong>Comprehension (3 min):</strong> Perguntas sobre o LUCA e a PAOLA, nunca sobre a Ana '
                         '(REGRA 27F). Ana responde ANTES de revelar, ja em reported speech.',
        'artifact': '<strong>Artefato (5 min):</strong> A transcricao de um recado de voz do dono de um B&amp;B em '
                    'Matera. Cada linha e uma fala direta: ela transforma em reported speech em voz alta. Depois as 3 '
                    'perguntas &mdash; ela responde antes de revelar. Atencao ao can&apos;t &rarr; couldn&apos;t e ao '
                    'here &rarr; there.',
        'ch5_trans': '<strong>Transicao pratica (1 min):</strong> Diga: &quot;Now we train. Errors, quick answers, '
                     'and your own stories.&quot;',
        'detective': '<strong>Detective (4 min):</strong> Ana corrige ANTES de clicar. Os 4 erros classicos: said me, '
                     'ordem de pergunta mantida (where was I), don&apos;t no lugar de not to, e o did dentro da '
                     'pergunta reportada.',
        'quickfire': '<strong>Quick Fire (6 min):</strong> UMA situacao por tela. Ana responde EM VOZ ALTA antes de '
                     'abrir as dicas. A 5a retoma a aula 14 (ser educada e clara ao mesmo tempo).',
        'speaking': '<strong>Speaking (5 min):</strong> Faca cada pergunta e espere a resposta COMPLETA. Exija pelo '
                    'menos um told me + to e um asked if. As respostas modelo sao sugestoes.',
        'building': '<strong>Sentence Building (4 min):</strong> Ana monta a frase completa em voz alta e clica para '
                    'comparar. No item 3, find vira had found. Toggle (REGRA 27E).',
        'answerkey': '<strong>Answer key (2 min):</strong> Abra so no fim, para conferir. A linha 8 e a pragmatica: '
                     'quem encena e quem minimiza a historia.',
        'ch6_trans': '<strong>Transicao role-play (1 min):</strong> Diga: &quot;From guided to free. Stories retold, '
                     'three times.&quot;',
        'rp1': '<strong>Role-play Guided (4 min):</strong> Primeiro voce e a Paola: diga 3 coisas e faca 2 perguntas '
               'em fala direta. Depois voce vira o Luca e ela reconta tudo. Corrija SO o verbo reportado (said / '
               'told / asked) e o passo para tras.',
        'rp2': '<strong>Role-play Semi-free (5 min):</strong> Voce e a amiga que nao ouviu o recado do Giorgio. '
               'Pergunte &quot;What did he say?&quot;, &quot;Did he ask anything?&quot;. Ela usa o artefato como '
               'apoio, mas sem ler.',
        'rp3': '<strong>Free Practice (6 min):</strong> Dois minutos, sem interrupcao. NAO corrija durante. Conte '
               'quantas frases reportadas ela usa e diga o numero no fim. Anote qualquer &quot;said me&quot; ou '
               'pergunta com inversao para o feedback.',
        'ch7_trans': '<strong>Transicao wrap-up (1 min):</strong> Diga: &quot;Let us close. Five phrases to '
                     'keep.&quot;',
        'survival': '<strong>Survival card (3 min):</strong> Toque cada frase e peca que ela repita. Na frase 2, '
                    'marque que nao ha inversao: if I had, nao if had I.',
        'checklist': '<strong>Checklist (2 min):</strong> Diga: &quot;Click each item if you feel confident.&quot; '
                     'Todos os 5 checks = aula completa e stamp no passaporte.',
        'badge': '<strong>Encerramento (2 min):</strong> Diga: &quot;Every story changes on the way, and now you can '
                 'tell it faithfully.&quot; Homework (oralmente, opcional): um audio de um minuto recontando uma '
                 'conversa real da semana, com pelo menos dois said/told, uma pergunta reportada e uma instrucao '
                 'reportada. Proxima aula: Wishes &amp; Regrets &mdash; wish e if only.',
    },

    # ------------------------------------------------------------ pre-class
    'pc': {
        'title': 'Telling It Like It Was -- Said, Told and Asked',
        'desc': 'A cappuccino in Bologna, a track in the Blue Mountains and a phone call from Paola: reported speech to retell what other people said.',
        'context_paras': [
            'Chiara has a small cafe in Bologna. One afternoon an Australian tourist asked for a cappuccino after '
            'lunch. Her grandmother <strong>told</strong> her that nobody drank cappuccino after eleven, and she '
            '<strong>asked</strong> the tourist <strong>if</strong> he <strong>had eaten</strong> lunch.',
            'The next day the tourist <strong>said</strong> he <strong>had told</strong> the story to his friends. '
            'But he <strong>exaggerated</strong>: in his version, the grandmother had shouted at him. Chiara heard '
            'the real story <strong>firsthand</strong>, so she knew it was not true.',
            'Ana loves stories like this one. But when a friend tells her a story about somebody else, she always '
            'takes it <strong>with a pinch of salt</strong> until she hears it from the person in the story.',
        ],
        'context_quiz': [
            ('"She asked the tourist if he had eaten lunch." The grandmother&rsquo;s original words were:',
             [('"Had you eaten lunch yesterday?"', False),
              ('"Have you eaten lunch?"', True),
              ('"You ate lunch."', False)]),
            ('Why did Chiara know that the tourist&rsquo;s version was not true?',
             [('She heard about it later from some of the friends at the tourist&rsquo;s hotel.', False),
              ('She was there and heard it firsthand.', True),
              ('Her grandmother told her.', False)]),
            ('What does Ana do with stories about other people?',
             [('She does not completely believe them until she hears them from the person in the story.', True),
              ('She repeats them to everybody.', False),
              ('She never listens to them.', False)]),
        ],
        'tip_title': 'Reported Speech',
        'tip_sub': 'Say vs tell, one step back in time, and questions that are not questions anymore.',
        'tip_rows': [
            ('say / tell', 'Say something, tell somebody', 'She <strong>told me</strong> she was tired.'),
            ('one step back', 'is &rarr; was, will &rarr; would, can &rarr; could', 'He said he <strong>would</strong> come.'),
            ('further back', 'past / present perfect &rarr; past perfect', 'She said she <strong>had found</strong> a house.'),
            ('yes / no questions', 'asked + if, normal word order', 'She asked <strong>if we had</strong> water.'),
            ('wh- questions', 'asked + where / what, normal word order', 'She asked <strong>where we were</strong> going.'),
            ('instructions', 'told + person + (not) to', 'She told us <strong>not to leave</strong> the track.'),
        ],
        'tip_never': 'She said me &middot; he asked where was I going &middot; she told us don\'t leave &middot; she '
                     'asked if did we have water. Tell needs a person, said does not, and a reported question has '
                     'normal word order.',
        'fills': [
            ('Paola said she ', 'was', ' too busy to travel.',
             'one word -- "I am too busy" one step back'),
            ('The ranger told us ', 'not to leave', ' the track.',
             'three words -- an instruction: "Don\'t leave the track"'),
            ('She asked me if I ', 'had eaten', ' lunch.',
             'two words -- "Have you eaten lunch?" one step back'),
            ('Luca ', 'told', ' me that Paola had found a house.',
             'one word -- say or tell? There is a person after it'),
            ('That is just ', 'hearsay', '. Nobody really knows what happened.',
             'one word -- information you heard from other people'),
            ('He said the fish was two meters long, but he always ', 'exaggerates', '.',
             'one word -- makes things sound bigger than they were'),
        ],
        'order_intro': 'Luca tells Ana about his phone call with Paola. Put the conversation in order.',
        'order': [
            'Ana! I just talked to Paola on the phone. You will not believe what she told me.',
            'Is this gossip, or did she tell you firsthand?',
            'Firsthand! She said she had found a little house by the sea.',
            'Really? Last month she said she was too busy to travel.',
            'She told me she had changed her mind. She asked if you could drive.',
            'Okay. Tell her I will think about it, and ask her what the dates are.',
        ],
        'quiz': [
            ('Your friend said: "I will call you tomorrow." The next week, you tell another friend:',
             [('"She told me that she will call me tomorrow, but she never called."', False),
              ('"She said she would call me the next day."', True),
              ('"She said me she would call."', False)]),
            ('The receptionist asked you: "Where are you from?" Later you say:',
             [('"She asked me where I was from."', True),
              ('"She asked me where was I from, and then she asked about my trip."', False),
              ('"She asked me where am I from."', False)]),
            ('A neighbor tells you a surprising story about another neighbor, but he did not see it himself. You think:',
             [('"This is firsthand, so I can repeat it to everybody on the street."', False),
              ('"It is only hearsay. I will take it with a pinch of salt."', True),
              ('"He is quoting her."', False)]),
            ('A friend says you hated the movie, but you only said it was long. You say:',
             [('"Please don\'t put words in my mouth."', True),
              ('"You heard it straight from the horse\'s mouth, so it must be completely true."', False),
              ('"That is a rumor about the movie."', False)]),
        ],
        'think': 'Think of a real conversation from this week. Record yourself retelling it: who said what, what '
                 'they asked you and what they told you to do. Use said, told and asked, at least one reported '
                 'question, one reported instruction and one of tonight&rsquo;s expressions.',
    },

    'complementary': [
        {'slot': 'series', 'icon': 'film', 'type': 'Film',
         'title': 'Big Fish (2003) &mdash; official trailer',
         'desc': 'A son tries to find the true story behind his father&rsquo;s tall tales: giants, witches and a fish '
                 'that nobody could catch. A whole film about a man who never tells it like it was.',
         'tip': 'after the trailer, retell two things the father said, with said and told: he told his son that...',
         'url': 'https://www.youtube.com/watch?v=M3YVTgTl-F0', 'cta': 'Watch on YouTube'},
        {'slot': 'podcast', 'icon': 'podcast', 'type': 'Podcast',
         'title': 'This American Life &mdash; 786: It&rsquo;s a Game Show, Act Three',
         'desc': 'A game of telephone played on the podcast Normal Gossip: one story, retold from person to person, '
                 'and you can hear exactly what changes on the way.',
         'tip': 'listen for one detail that each person leaves out or exaggerates, and say it in reported speech.',
         'url': 'https://www.thisamericanlife.org/786/its-a-game-show/act-three-7',
         'cta': 'Listen on This American Life'},
        {'slot': 'youtube', 'icon': 'video', 'type': 'Video',
         'title': 'How false news can spread &mdash; Noah Tavlin (TED-Ed)',
         'desc': 'A short animated lesson about how a story that nobody checked can travel from one source to '
                 'another until everybody believes it.',
         'tip': 'pause at the end and explain the main idea with said and reported: the video said that...',
         'url': 'https://www.youtube.com/watch?v=cSKGa_7XJkg', 'cta': 'Watch on YouTube'},
    ],
}
