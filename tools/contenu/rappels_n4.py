# Rappels surprise N4 (bouton ⚡ du moteur) → data/rappels-n4.json
# Usage : python3 tools/contenu/rappels_n4.py data/rappels-n4.json [--complet]
# Chaque question met un mot N4 en contexte et mélange au moins 2 notions du N4.
# `lecons` sert seulement aux contrôles (couverture ≥ 3 par leçon, mot de la leçon présent) : il n'est pas écrit dans le JSON.
# Ne jamais renuméroter une question publiée (id v4-rNNN).
import sys, json, re

QS = []
def R(n, lecons, q, jp, choices, fr, explain, notions, a=0):
    QS.append({"n": n, "lecons": lecons, "q": q, "jp": jp, "choices": choices, "a": a,
               "fr": fr, "explain": explain, "notions": notions})

DEUX = "Complète les deux trous."
UN = "Complète la phrase."

# ---------------------------------------------------------------- échantillon (10)
R(1, ["v4-48", "v4-60"], DEUX,
  "{電車|でんしゃ}の{中|なか}でさいふを＿。それで、{帰|かえ}りのきっぷが＿。",
  [["おとしてしまいました", "{買|か}えませんでした"],
   ["おちてしまいました", "{買|か}えませんでした"],
   ["おとしておきました", "{買|か}えませんでした"],
   ["おとしてしまいました", "{買|か}いませんでした"]],
  "J'ai perdu mon portefeuille dans le train. Du coup, je n'ai pas pu acheter mon billet de retour.",
  "**さいふを** : を demande le verbe transitif **おとす** (faire tomber, perdre) ; おちる (tomber tout seul) se construit avec が. "
  "**〜てしまいました** = c'est arrivé, et c'est regrettable ; 〜ておきました = fait exprès, à l'avance : absurde pour un portefeuille perdu. "
  "Avec **きっぷが**, il faut le potentiel **{買|か}えませんでした** (je n'ai pas pu) ; {買|か}いませんでした demanderait を et voudrait dire « je ne l'ai pas acheté ».",
  ["おちる / おとす", "〜てしまう / 〜ておく", "potentiel + が"])

R(2, ["v4-55", "v4-78", "v4-51"], DEUX,
  "このしりょうは{字|じ}が＿て、なかなか＿。",
  [["こまかく", "{読|よ}めません"],
   ["こまかく", "{読|よ}めます"],
   ["こまかい", "{読|よ}めません"],
   ["やわらかく", "{読|よ}めません"]],
  "Les caractères de ce document sont tout petits, j'ai du mal à le lire.",
  "**なかなか + négatif** = « pas facilement » : なかなか{読|よ}めません. Avec une forme affirmative, なかなか veut dire « assez, plutôt » : "
  "なかなか{読|よ}めます contredit « les caractères sont petits ». Adjectif en い + て : こまか**い** → こまか**くて** (jamais こまかいて). "
  "やわらかい (mou, tendre) ne se dit pas de caractères.",
  ["なかなか〜ない", "adjectif en い + て", "potentiel"])

R(3, ["v4-72", "v4-71"], "Tu parles à ton patron. Complète la phrase.",
  "{社長|しゃちょう}、ハワイ{旅行|りょこう}のお{写真|しゃしん}を＿もよろしいでしょうか。",
  ["はいけんして", "ごらんになって", "はいけんになって", "{見|み}られて"],
  "Monsieur le président, puis-je regarder les photos de votre voyage à Hawaï ?",
  "お{写真|しゃしん} : les photos du président. C'est **moi** qui les regarde : verbe de modestie **はいけんする** → はいけんしてもよろしいでしょうか (〜てもいい, en très poli). "
  "ごらんになる est un verbe de respect : pour ce que fait le président, jamais pour moi. はいけんになる mélange les deux et n'existe pas. "
  "{見|み}られる (respect en 〜られる) ne s'emploie pas non plus pour soi.",
  ["はいけんする / ごらんになる", "〜てもよろしいでしょうか"])

R(4, ["v4-71", "v4-72", "v4-46"], DEUX,
  "{明日|あした}、{田中|たなか}{先生|せんせい}が{東京|とうきょう}に＿ので、{私|わたし}が{駅|えき}までおむかえに＿。",
  [["いらっしゃる", "まいります"],
   ["まいる", "いらっしゃいます"],
   ["いらっしゃる", "いらっしゃいます"],
   ["まいる", "まいります"]],
  "Demain, le professeur Tanaka vient à Tokyo, alors j'irai le chercher à la gare.",
  "Le professeur vient : verbe de **respect** **いらっしゃる**. Moi, je vais le chercher : verbe de **modestie** **まいります** "
  "(おむかえに{行|い}きます → おむかえにまいります). Le respect ne s'emploie jamais pour soi, la modestie jamais pour le professeur : "
  "les trois autres choix inversent ou mélangent les deux.",
  ["いらっしゃる (respect)", "まいる (modestie)", "むかえに{行|い}く"])

R(5, ["v4-60", "v4-63", "v4-80", "v4-55"], DEUX,
  "{天気|てんき}よほうでは{一日中|いちにちじゅう}{晴|は}れると{言|い}っていました。＿、{午後|ごご}から{急|きゅう}に{雨|あめ}が{降|ふ}り＿。",
  [["しかし", "{出|だ}しました"],
   ["それで", "{出|だ}しました"],
   ["それに", "{出|だ}しました"],
   ["しかし", "つづけました"]],
  "La météo avait annoncé du beau temps toute la journée. Pourtant, l'après-midi, il s'est mis à pleuvoir d'un coup.",
  "Ce qui arrive est le **contraire** de ce qu'on attendait : **しかし** (pourtant). それで annonce une conséquence (« du coup ») "
  "et それに ajoute une information (« en plus ») : aucun des deux ne marque l'opposition. "
  "**〜{出|だ}す** = se mettre soudain à : il va avec **{急|きゅう}に**. 〜つづける (continuer à) ne va pas avec un changement soudain.",
  ["しかし / それで / それに", "〜{出|だ}す", "{急|きゅう}に"])

R(6, ["v4-49", "v4-70", "v4-68"], UN,
  "この{町|まち}の{人口|じんこう}が、{十年|じゅうねん}で{二|に}ばいに＿。",
  ["ふえました", "ふやしました", "へりました", "{上|あ}げました"],
  "La population de cette ville a doublé en dix ans.",
  "**〜ばいにふえる** = être multiplié par … ({二|に}ばい = deux fois plus). La population augmente toute seule (が) : verbe intransitif **ふえる**. "
  "ふやす et {上|あ}げる sont transitifs : il faudrait quelqu'un qui augmente quelque chose (を). "
  "へる (diminuer) contredit « deux fois plus ».",
  ["〜ばい", "ふえる / ふやす", "が + intransitif"])

R(7, ["v4-44"], DEUX,
  "ぐあいが＿なら、{今日|きょう}は{早|はや}く＿ほうがいいですよ。",
  [["{悪|わる}い", "{帰|かえ}った"],
   ["{悪|わる}い", "{帰|かえ}らなかった"],
   ["{悪|わる}い", "{帰|かえ}って"],
   ["いい", "{帰|かえ}った"]],
  "Si tu ne te sens pas bien, tu ferais mieux de rentrer tôt aujourd'hui.",
  "Conseil : **〜たほうがいい** (forme en た + ほうがいい). Au négatif, on dit 〜**ない**ほうがいい, jamais 〜なかったほうがいい. "
  "La forme en て ne se combine pas avec ほうがいい. ぐあいが**いい** (on va bien) ne justifie pas de rentrer.",
  ["ぐあい", "〜たほうがいい", "〜なら"])

R(8, ["v4-44", "v4-55"], DEUX,
  "この{薬|くすり}を{飲|の}めば、＿{三日|みっか}でかぜが＿でしょう。",
  [["きっと", "なおる"],
   ["きっと", "なおす"],
   ["ぜひ", "なおる"],
   ["なかなか", "なおる"]],
  "Si tu prends ce médicament, ton rhume guérira sûrement en trois jours.",
  "**かぜが** : le rhume guérit tout seul → verbe intransitif **なおる** ; なおす (réparer, soigner quelque chose) demande を. "
  "**きっと** (sûrement) va avec **〜でしょう**. ぜひ sert à un souhait ou une invitation (ぜひ{来|き}てください), pas à une prévision. "
  "なかなか + affirmatif veut dire « assez » : ça ne va pas avec « guérira en trois jours ».",
  ["なおる / なおす", "きっと〜でしょう", "〜ば"])

R(9, ["v4-58", "v4-80"], DEUX,
  "{牛肉|ぎゅうにく}を＿、かたくて{食|た}べ＿です。",
  [["やきすぎて", "にくい"],
   ["やきすぎて", "やすい"],
   ["やけすぎて", "にくい"],
   ["やきながら", "にくい"]],
  "J'ai trop fait cuire le bœuf : il est dur, difficile à manger.",
  "**やく** (faire griller) + **すぎる** → やきすぎる (trop cuire). Avec **を**, c'est le transitif やく ; やける (ça cuit) ne prend pas を. "
  "Viande dure → **{食|た}べにくい** (difficile à manger) ; 〜やすい (facile à) contredit かたくて. "
  "〜ながら (en même temps que) n'explique pas pourquoi la viande est dure.",
  ["〜すぎる", "〜にくい / 〜やすい", "やく / やける"])

R(10, ["v4-77", "v4-46"], UN,
  "{先週|せんしゅう}、{友|とも}だちが{私|わたし}の{引|ひ}っこしを＿。ほんとうにうれしかったです。",
  ["てつだってくれました", "てつだってあげました", "てつだってさしあげました", "てつだわれました"],
  "La semaine dernière, mon ami m'a aidé à déménager. J'étais vraiment content.",
  "Quelqu'un fait quelque chose **pour moi** ({私|わたし}の{引|ひ}っこし) et c'est lui le sujet (が) : **〜てくれる**. "
  "〜てあげる, c'est rendre service à quelqu'un d'autre que moi ; さしあげる en est la forme de modestie, faux pour la même raison. "
  "てつだわれる (passif) ne va pas avec {友|とも}だちが … を.",
  ["てつだう", "〜てくれる / 〜てあげる", "passif"])


# ---------------------------------------------------------------- bloc 9 (leçons 41 à 45)
R(11, ["v4-41"], UN,
  "{妹|いもうと}は{私|わたし}があげたプレゼントをとても＿くれました。",
  ["よろこんで", "うれしくて", "さびしがって"],
  "Ma petite sœur a été très contente du cadeau que je lui ai offert.",
  "**よろこぶ** est un verbe : il prend **を** (プレゼントをよろこぶ) et sert pour les sentiments des autres ; avec 〜てくれる, elle me fait ce plaisir. "
  "うれしい est un adjectif : il ne prend pas を. さびしがる (se sentir seul) n'a rien à voir avec un cadeau.",
  ["よろこぶ / うれしい", "〜てくれる"])

R(12, ["v4-41"], DEUX,
  "むすこから「{今|いま}、{着|つ}いたよ」とメールが＿ので、＿。",
  [["{来|き}た", "{安心|あんしん}しました"],
   ["{来|き}た", "{心配|しんぱい}しました"],
   ["した", "{安心|あんしん}しました"],
   ["{来|き}た", "{安心|あんしん}させました"]],
  "Mon fils m'a envoyé « Je viens d'arriver », alors j'ai été rassuré.",
  "Une nouvelle qui enlève l'inquiétude → **{安心|あんしん}する** ; {心配|しんぱい}する (s'inquiéter) contredit le message. "
  "Un message arrive : メールが**{来|く}る** (メールがする ne se dit pas). "
  "{安心|あんしん}させる (rassurer quelqu'un) : ici, c'est moi qui suis rassuré.",
  ["{安心|あんしん} / {心配|しんぱい}", "〜ので", "causatif"])

R(13, ["v4-41"], DEUX,
  "{来週|らいしゅう}、{友|とも}だちが{遊|あそ}びに＿ので、とても{楽|たの}しみに＿。",
  [["{来|く}る", "しています"],
   ["{来|く}る", "なっています"],
   ["{来|き}た", "しています"],
   ["{来|く}る", "あります"]],
  "La semaine prochaine, un ami vient me voir : j'ai très hâte.",
  "**〜を{楽|たの}しみにしている** = avoir hâte de (expression fixe avec **する**) ; 〜になっている, 〜にある ne vont pas. "
  "**{来週|らいしゅう}** est futur : forme non passée {来|く}る, pas {来|き}た.",
  ["{楽|たの}しみにする", "〜ている", "temps du verbe"])

R(14, ["v4-41", "v4-55", "v4-48"], DEUX,
  "{毎日|まいにち}いっしょうけんめい{勉強|べんきょう}した＿、{試験|しけん}におちてしまいました。ほんとうに＿です。",
  [["のに", "ざんねん"],
   ["ので", "ざんねん"],
   ["から", "ざんねん"],
   ["のに", "{安心|あんしん}"]],
  "J'avais étudié de toutes mes forces tous les jours, et pourtant j'ai échoué à l'examen. C'est vraiment dommage.",
  "Le résultat est le contraire de l'effort : **〜のに** (alors que, pourtant). ので et から annoncent une cause : "
  "« j'ai échoué **parce que** j'ai étudié » n'a pas de sens. Un échec est **ざんねん** (dommage), pas {安心|あんしん} (rassurant).",
  ["〜のに / 〜ので", "ざんねん", "〜てしまう"])

R(15, ["v4-41"], UN,
  "{弟|おとうと}は{小|ちい}さいころから{犬|いぬ}を＿います。",
  ["こわがって", "こわくて", "こわそうで", "こわく"],
  "Mon petit frère a peur des chiens depuis qu'il est petit.",
  "Pour la peur **d'un autre**, on emploie **こわがる** (verbe, avec を) : {犬|いぬ}をこわがっている. "
  "こわい est un adjectif : il ne prend pas を et ne se met pas devant います (こわくています n'existe pas). "
  "こわそう (avoir l'air effrayant) ne se conjugue pas ainsi.",
  ["こわい → こわがる", "〜ている (état qui dure)"])

R(16, ["v4-42"], DEUX,
  "{兄|あに}はとても＿いるので、もっと{食|た}べた＿。",
  [["やせて", "ほうがいいです"],
   ["{太|ふと}って", "ほうがいいです"],
   ["やせて", "ことがあります"],
   ["{太|ふと}って", "ことがあります"]],
  "Mon grand frère est très maigre, il ferait mieux de manger plus.",
  "**やせている / {太|ふと}っている** décrivent l'état (〜ている). Quelqu'un de **maigre** doit manger plus ; "
  "{太|ふと}っている contredit le conseil. Conseil = **〜たほうがいい** ; 〜たことがある (avoir déjà fait) ne donne pas de conseil.",
  ["やせる / {太|ふと}る + 〜ている", "〜たほうがいい"])

R(17, ["v4-42"], DEUX,
  "むすめは{母親|ははおや}＿よく＿います。",
  [["に", "にて"],
   ["を", "にて"],
   ["に", "にって"]],
  "Ma fille ressemble beaucoup à sa mère.",
  "**〜ににている** = ressembler à (particule **に**, et toujours 〜ている pour l'état). "
  "にる n'a pas de complément en を. にる est du groupe 2 : にて, jamais にって.",
  ["にる + 〜ている", "particule に"])

R(18, ["v4-42"], DEUX,
  "{田中|たなか}さんはとても＿{人|ひと}で、{仕事|しごと}もいつも＿します。",
  [["まじめな", "ていねいに"],
   ["まじめに", "ていねいに"],
   ["まじめな", "ていねいな"],
   ["まじめな", "らんぼうに"]],
  "M. Tanaka est quelqu'un de très sérieux, et il travaille toujours avec soin.",
  "Adjectif en な **devant un nom** : まじめ**な**{人|ひと}. **Devant un verbe**, on met に : ていねい**に**します. "
  "らんぼうに (brutalement) ne va pas avec « sérieux … aussi (も) ».",
  ["adjectif en な : な / に", "まじめ, ていねい"])

R(19, ["v4-42"], DEUX,
  "{弟|おとうと}は{私|わたし}＿せが＿。",
  [["より", "{高|たか}いです"],
   ["ほど", "{高|たか}いです"],
   ["より", "{長|なが}いです"],
   ["と", "{高|たか}いです"]],
  "Mon petit frère est plus grand que moi.",
  "Comparaison : **AはBより〜** (A est plus … que B). ほど ne s'emploie qu'avec un négatif (私ほど{高|たか}くない). "
  "La taille d'une personne : **せが{高|たか}い**, jamais せが{長|なが}い.",
  ["より / ほど", "せが{高|たか}い"])

R(20, ["v4-42", "v4-44"], UN,
  "{部長|ぶちょう}は{時間|じかん}に＿{人|ひと}です。{一分|いっぷん}おくれても{注意|ちゅうい}されます。",
  ["きびしい", "やさしい", "ていねいな", "ひどい"],
  "Le chef est très strict sur l'heure : même avec une minute de retard, on se fait reprendre.",
  "**〜にきびしい** = strict sur … ; la deuxième phrase (on se fait reprendre pour une minute) le confirme. "
  "やさしい contredit la suite. ていねい et ひどい ne se construisent pas avec {時間|じかん}に.",
  ["〜にきびしい", "passif ({注意|ちゅうい}される)", "〜ても"])

R(21, ["v4-43"], "Tu parles à M. Yamada, un homme marié. Complète les deux trous.",
  "A：{山田|やまだ}さん、＿はお{元気|げんき}ですか。　B：ええ、おかげさまで、＿も{元気|げんき}です。",
  [["おくさん", "つま"],
   ["つま", "おくさん"],
   ["おくさん", "おくさん"],
   ["つま", "つま"]],
  "A : Monsieur Yamada, votre femme va bien ? B : Oui, merci, elle va bien aussi.",
  "La femme **des autres** : **おくさん**. Sa propre femme : **つま**. A parle de la femme de M. Yamada, "
  "M. Yamada parle de la sienne. Inverser ou mélanger les deux est impoli ou bizarre.",
  ["おくさん / つま", "おかげさまで"])

R(22, ["v4-43", "v4-53"], DEUX,
  "{父|ちち}の＿に、いい{会社|かいしゃ}を＿もらいました。",
  [["{知|し}り{合|あ}い", "しょうかいして"],
   ["{知|し}り{合|あ}い", "しょうかいされて"],
   ["{知|し}り{合|あ}う", "しょうかいして"],
   ["{知|し}り{合|あ}い", "しょうかいさせて"]],
  "Une connaissance de mon père m'a présenté une bonne entreprise.",
  "**{知|し}り{合|あ}い** est le nom (une connaissance) ; après の, il faut un nom, pas le verbe {知|し}り{合|あ}う. "
  "**〜てもらう** = recevoir un service : forme en て simple. しょうかいされて (passif) et しょうかいさせて (causatif) ne vont pas avec もらう ici.",
  ["{知|し}り{合|あ}い", "〜てもらう"])

R(23, ["v4-43"], UN,
  "{姉|あね}に{先週|せんしゅう}、{赤|あか}ちゃんが＿ばかりです。",
  ["{生|う}まれた", "{生|う}まれる", "{生|う}んだ", "{生|う}まれて"],
  "Ma grande sœur vient d'avoir un bébé la semaine dernière.",
  "**〜たばかり** = venir de (forme en た). Avec **{赤|あか}ちゃんが**, le verbe est **{生|う}まれる** (naître) ; "
  "{生|う}む (mettre au monde) aurait ma sœur comme sujet : {姉|あね}が{赤|あか}ちゃんを{生|う}んだ.",
  ["〜たばかり", "{生|う}まれる / {生|う}む"])

R(24, ["v4-43"], "Tu parles de ta famille à ton professeur. Complète la phrase.",
  "＿は{今年|ことし}{九十|きゅうじゅう}さいになります。",
  ["そふ", "おじいさま", "そふさん"],
  "Mon grand-père aura quatre-vingt-dix ans cette année.",
  "Devant quelqu'un d'extérieur, sa propre famille se dit avec les mots **simples** : **そふ**. "
  "おじいさま est très poli : pour le grand-père **des autres**. On ne met jamais さん à sa propre famille.",
  ["そふ / おじいさま", "〜さいになる"])

R(25, ["v4-43"], UN,
  "{子|こ}どものころ、{親|おや}は{私|わたし}にピアノを＿。",
  ["ならわせました", "ならいました", "ならわれました", "ならわせられました"],
  "Quand j'étais petit, mes parents m'ont fait prendre des cours de piano.",
  "Les parents font faire quelque chose **à moi** (私に) : **causatif** ならわせる. ならいました dirait que les parents ont appris. "
  "Le passif ならわれる n'a pas de sens ici. ならわせられる (causatif passif) demande 私は{親|おや}に…",
  ["causatif", "{親|おや}"])

R(26, ["v4-44"], DEUX,
  "サッカーの{試合|しあい}で{足|あし}に＿をして、{一週間|いっしゅうかん}＿しました。",
  [["けが", "{入院|にゅういん}"],
   ["けが", "たいいん"],
   ["びょうき", "{入院|にゅういん}"],
   ["けが", "ちゅうしゃ"]],
  "Je me suis blessé à la jambe pendant un match de foot et j'ai été hospitalisé une semaine.",
  "**けがをする** = se blesser (〜にけがをする : à tel endroit) ; びょうきをする ne se dit pas d'une jambe. "
  "Une semaine à l'hôpital : **{入院|にゅういん}する** ; たいいんする (en sortir) ne dure pas une semaine. ちゅうしゃ = piqûre (ou parking).",
  ["けがをする", "{入院|にゅういん} / たいいん"])

R(27, ["v4-44", "v4-73"], DEUX,
  "{入院|にゅういん}している{友|とも}だちの＿に{行|い}って、{帰|かえ}るときに「＿」と{言|い}いました。",
  [["おみまい", "お{大事|だいじ}に"],
   ["おみまい", "おじゃまします"],
   ["おいわい", "お{大事|だいじ}に"],
   ["おみまい", "おめでとうございます"]],
  "Je suis allé voir un ami hospitalisé, et en partant je lui ai dit « Prends soin de toi ».",
  "Rendre visite à un malade : **おみまいに{行|い}く** ; おいわい, c'est pour fêter un événement heureux. "
  "En quittant un malade : **お{大事|だいじ}に**. おじゃまします se dit en **entrant** chez quelqu'un, おめでとう pour féliciter.",
  ["おみまい", "お{大事|だいじ}に", "〜に{行|い}く"])

R(28, ["v4-44", "v4-80"], DEUX,
  "{医者|いしゃ}から、おさけを{飲|の}み＿ないように＿。",
  [["すぎ", "{注意|ちゅうい}されました"],
   ["すぎ", "{注意|ちゅうい}しました"],
   ["やすく", "{注意|ちゅうい}されました"],
   ["すぎて", "{注意|ちゅうい}されました"]],
  "Le médecin m'a averti de ne pas trop boire d'alcool.",
  "**〜すぎる** (trop) → {飲|の}みすぎない : radical + すぎ + ない. **〜ないように{注意|ちゅうい}する** = avertir de ne pas…. "
  "C'est le médecin qui avertit (から) et moi qui le reçois : passif **{注意|ちゅうい}されました**. "
  "{飲|の}みやすくない (pas facile à boire) et {飲|の}みすぎてない ne vont pas avec ように ici.",
  ["〜すぎる", "〜ないように", "passif"])

R(29, ["v4-45", "v4-61"], DEUX,
  "てんらんかいのえ＿、{手|て}で＿はいけません。",
  [["に", "さわって"],
   ["に", "さわっても"],
   ["に", "さわる"],
   ["に", "さわらなくて"]],
  "On ne doit pas toucher les tableaux de l'exposition avec les mains.",
  "Interdiction : **〜てはいけない** (forme en て + は). 〜てもいけない et la forme du dictionnaire ne se construisent pas ainsi. "
  "さわらなくてはいけない veut dire « il faut toucher » : absurde dans une exposition. さわる se construit avec **に**.",
  ["〜てはいけない", "〜なくてはいけない", "さわる (に)"])

R(30, ["v4-45"], UN,
  "あの{古|ふる}い{木|き}は、{強|つよ}い{風|かぜ}で{今|いま}にも＿そうです。あぶないですね。",
  ["たおれ", "たおし", "たおれて"],
  "Ce vieil arbre a l'air sur le point de tomber avec ce vent fort. C'est dangereux.",
  "**〜そうだ (apparence)** : radical + そう → たおれそう (on dirait qu'il va tomber) ; {今|いま}にも (d'un instant à l'autre) l'annonce. "
  "L'arbre tombe tout seul : **たおれる** ; たおす (faire tomber) demande quelqu'un et を. たおれてそう n'existe pas.",
  ["〜そうだ (apparence)", "たおれる / たおす"])

R(31, ["v4-45", "v4-49", "v4-66"], DEUX,
  "{電池|でんち}が＿、とけいが{動|うご}かなく＿。",
  [["なくなって", "なりました"],
   ["なくして", "なりました"],
   ["なくなって", "しました"],
   ["なくなって", "ありました"]],
  "La pile est vide, et la montre ne marche plus.",
  "**{電池|でんち}が** : verbe intransitif **なくなる** (il n'y en a plus) ; なくす (perdre) demande を. "
  "Changement d'état : **〜なくなる** (ne plus …) → {動|うご}かなく**なりました**. 〜なくしました, 〜なくありました n'existent pas.",
  ["なくなる / なくす", "〜なくなる (changement)", "{動|うご}く"])

R(32, ["v4-45", "v4-48"], DEUX,
  "たくさん{運動|うんどう}したので、のどが＿。つめたい{水|みず}が＿です。",
  [["かわきました", "{飲|の}みたい"],
   ["かわかしました", "{飲|の}みたい"],
   ["わきました", "{飲|の}みたい"],
   ["かわきました", "{飲|の}ませたい"]],
  "J'ai fait beaucoup de sport, j'ai soif. J'ai envie d'eau fraîche.",
  "Avoir soif : **のどがかわく** (intransitif) ; かわかす = faire sécher quelque chose (を). わく = bouillir. "
  "Mon envie : **〜たい** ; {飲|の}ませたい (vouloir faire boire quelqu'un) ne va pas.",
  ["のどがかわく", "〜たい", "{運動|うんどう}する"])

R(33, ["v4-45", "v4-63"], DEUX,
  "{公園|こうえん}で{子|こ}どもたちがいしを＿いたので、「あぶないから、＿ないで」と{言|い}いました。",
  [["なげて", "なげ"],
   ["なげて", "ひろわ"],
   ["なげて", "なげて"]],
  "Au parc, des enfants lançaient des pierres, alors je leur ai dit : « C'est dangereux, ne lancez pas ! »",
  "Ce qui est dangereux, c'est **lancer** (なげる) des pierres, pas les ramasser (ひろう). "
  "Interdiction familière : **〜ないで** se forme sur la forme en ない : なげ**ないで** (なげてないで n'existe pas).",
  ["なげる / ひろう", "〜ないで", "〜ていた"])


# ---------------------------------------------------------------- bloc 10 (leçons 46 à 50)
R(34, ["v4-46"], UN,
  "{駅|えき}の{前|まえ}に{人|ひと}がたくさん＿います。{何|なに}かあったのでしょうか。",
  ["{集|あつ}まって", "{集|あつ}めて", "{集|あつ}まれて"],
  "Il y a plein de gens rassemblés devant la gare. Il s'est passé quelque chose ?",
  "**{人|ひと}が** : les gens se rassemblent d'eux-mêmes → intransitif **{集|あつ}まる** + 〜ている (état). "
  "{集|あつ}める (rassembler quelque chose) demande を. {集|あつ}まれる n'existe pas.",
  ["{集|あつ}まる / {集|あつ}める", "〜ている", "〜のでしょうか"])

R(35, ["v4-46"], UN,
  "{妹|いもうと}は{毎日|まいにち}{電車|でんしゃ}で{学校|がっこう}に＿います。",
  ["{通|かよ}って", "とおって", "すぎて", "{進|すす}んで"],
  "Ma petite sœur va à l'école en train tous les jours.",
  "Aller **régulièrement** quelque part : **〜に{通|かよ}う** + 〜ている (habitude). "
  "とおる (passer par) prend を : {学校|がっこう}の{前|まえ}をとおる. すぎる (dépasser) et {進|すす}む (avancer) ne disent pas l'habitude.",
  ["{通|かよ}う / {通|とお}る", "〜ている (habitude)"])

R(36, ["v4-46"], UN,
  "{友|とも}だちが{国|くに}へ{帰国|きこく}するので、くうこうまで＿に{行|い}きました。",
  ["{見送|みおく}り", "むかえ", "{見送|みおく}って"],
  "Mon ami rentre dans son pays, alors je suis allé l'accompagner à l'aéroport.",
  "Quelqu'un **part** : on va le **{見送|みおく}る** ; むかえる, c'est accueillir quelqu'un qui arrive. "
  "But d'un déplacement : **radical + に{行|い}く** → {見送|みおく}りに{行|い}く (pas la forme en て).",
  ["{見送|みおく}る / むかえる", "radical + に{行|い}く"])

R(37, ["v4-46", "v4-72"], "Tu parles à ton professeur. Complète la phrase.",
  "よろしければ、{私|わたし}が{京都|きょうと}を＿しましょうか。",
  ["ごあんない", "あんないして", "おあんない", "あんないさせ"],
  "Si vous voulez, je peux vous faire visiter Kyoto.",
  "Faire quelque chose **pour** une personne respectée : modestie **ご + nom + する** → ごあんないします. "
  "あんない est un mot sino-japonais : préfixe **ご**, pas お. あんないしてしましょうか et あんないさせしましょうか n'existent pas.",
  ["お / ご〜する (modestie)", "あんないする"])

R(38, ["v4-46"], DEUX,
  "{電車|でんしゃ}は{九時|くじ}に{東京|とうきょう}＿{出発|しゅっぱつ}して、{十一時|じゅういちじ}に{京都|きょうと}＿とうちゃくします。",
  [["を", "に"],
   ["に", "を"],
   ["を", "を"],
   ["で", "に"]],
  "Le train part de Tokyo à neuf heures et arrive à Kyoto à onze heures.",
  "Le lieu qu'on **quitte** : **〜を{出発|しゅっぱつ}する** ; le lieu où on **arrive** : **〜にとうちゃくする** (comme 〜に{着|つ}く). "
  "で marque le lieu d'une action, pas un départ.",
  ["〜を{出発|しゅっぱつ}する", "〜にとうちゃくする"])

R(39, ["v4-47", "v4-57"], UN,
  "ニュースによると、{来月|らいげつ}から{電車|でんしゃ}の{料金|りょうきん}が＿そうです。",
  ["{上|あ}がる", "{上|あ}げる", "{上|あ}がって"],
  "D'après les informations, le prix du train va augmenter le mois prochain.",
  "**〜によると … そうだ** = d'après …, il paraît que : forme simple + そうです. "
  "**{料金|りょうきん}が** : le prix monte → intransitif **{上|あ}がる** ; {上|あ}げる (augmenter quelque chose) demande を.",
  ["{上|あ}がる / {上|あ}げる", "〜によると〜そうだ"])

R(40, ["v4-47"], UN,
  "{駅|えき}の{前|まえ}に、{去年|きょねん}{新|あたら}しいビルが＿。",
  ["{建|た}ちました", "{建|た}てました", "{建|た}ちられました"],
  "L'an dernier, un nouvel immeuble a été construit devant la gare.",
  "**ビルが** : l'immeuble « se construit » → intransitif **{建|た}つ**. {建|た}てる (construire) demande quelqu'un et を : "
  "{会社|かいしゃ}がビルを{建|た}てました. {建|た}ちられる n'existe pas.",
  ["{建|た}つ / {建|た}てる", "が + intransitif"])

R(41, ["v4-47"], DEUX,
  "あの{店|みせ}の{前|まえ}にはいつも{人|ひと}が＿いて、パンがすぐ＿しまいます。",
  [["ならんで", "{売|う}れて"],
   ["ならべて", "{売|う}れて"],
   ["ならんで", "{売|う}って"]],
  "Il y a toujours la queue devant cette boutique, et le pain part tout de suite.",
  "**{人|ひと}がならぶ** : les gens font la queue (intransitif) ; ならべる (aligner quelque chose) demande を. "
  "**パンが{売|う}れる** = le pain se vend ; パンが{売|う}って ne va pas : {売|う}る demande un vendeur et を.",
  ["ならぶ / ならべる", "{売|う}れる / {売|う}る", "〜てしまう"])

R(42, ["v4-47"], UN,
  "{家|いえ}から{遠|とお}いので、{来月|らいげつ}から{仕事|しごと}を＿ことにしました。",
  ["かえる", "かわる", "かえた"],
  "C'est loin de chez moi, alors j'ai décidé de changer de travail le mois prochain.",
  "**〜ことにする** (décider de) se met après la forme **du dictionnaire** : かえる. "
  "**{仕事|しごと}を** : transitif **かえる** (changer quelque chose) ; かわる (ça change) ne prend pas を.",
  ["かわる / かえる", "〜ことにする"])

R(43, ["v4-47"], DEUX,
  "{明日|あした}の{朝|あさ}、{私|わたし}＿{六時|ろくじ}に＿くれませんか。",
  [["を", "{起|お}こして"],
   ["を", "{起|お}きて"],
   ["が", "{起|お}こして"],
   ["に", "{起|お}こして"]],
  "Demain matin, tu pourrais me réveiller à six heures ?",
  "Réveiller **quelqu'un** : **〜を{起|お}こす** (transitif). {起|お}きる (se lever, se réveiller) ne prend pas を. "
  "Demander un service : **〜てくれませんか**.",
  ["{起|お}きる / {起|お}こす", "〜てくれませんか"])

R(44, ["v4-47"], UN,
  "{雨|あめ}の{日|ひ}が、もう{一週間|いっしゅうかん}も＿います。",
  ["つづいて", "つづけて", "つづきて"],
  "Ça fait déjà une semaine qu'il pleut tous les jours.",
  "**{雨|あめ}の{日|ひ}が** : ça continue tout seul → intransitif **つづく** ; つづける (continuer quelque chose) demande を. "
  "つづく est du groupe 1 : つづ**いて**. **〜も** après une durée insiste : « une semaine entière ».",
  ["つづく / つづける", "durée + も"])

R(45, ["v4-48"], UN,
  "なくしたかぎが＿よかったです。",
  ["{見|み}つかって", "{見|み}つけて", "{見|み}つかれて"],
  "Heureusement, j'ai retrouvé la clé que j'avais perdue.",
  "**かぎが** : la clé est retrouvée → intransitif **{見|み}つかる** ; {見|み}つける (trouver) demande を. "
  "**〜てよかった** = heureusement que…. {見|み}つかれる n'existe pas.",
  ["{見|み}つかる / {見|み}つける", "〜てよかった"])

R(46, ["v4-48"], DEUX,
  "ビールをれいぞうこで＿おいたので、よく＿います。",
  [["ひやして", "ひえて"],
   ["ひえて", "ひやして"],
   ["ひやして", "ひやして"],
   ["ひえて", "ひえて"]],
  "J'avais mis la bière au frigo à l'avance, alors elle est bien fraîche.",
  "**ビールを** + 〜ておく (faire à l'avance) : transitif **ひやす**. "
  "Résultat, la bière est fraîche (sujet sous-entendu, ça refroidit tout seul) : intransitif **ひえる** + 〜ている.",
  ["ひえる / ひやす", "〜ておく", "〜ている"])

R(47, ["v4-48"], UN,
  "おゆが＿ら、おちゃを{入|い}れてください。",
  ["わいた", "わかした", "わかせた"],
  "Quand l'eau aura bouilli, prépare le thé.",
  "**おゆが** : l'eau bout toute seule → intransitif **わく**, et **〜たら** se forme sur la forme en た : わいたら. "
  "わかす (faire bouillir) demande を. わかせる n'est pas le bon verbe.",
  ["わく / わかす", "〜たら"])

R(48, ["v4-48", "v4-51"], DEUX,
  "{会議|かいぎ}で、{旅行|りょこう}の{場所|ばしょ}＿{京都|きょうと}＿きまりました。",
  [["が", "に"],
   ["を", "に"],
   ["が", "を"],
   ["を", "で"]],
  "À la réunion, on a choisi Kyoto comme destination du voyage.",
  "**きまる** est intransitif : ce qui est décidé prend **が** ; ce sur quoi on tombe d'accord prend **に** (〜にきまる). "
  "を irait avec le transitif きめる : {場所|ばしょ}を{京都|きょうと}にきめました.",
  ["きまる / きめる", "〜にきまる"])

R(49, ["v4-48"], UN,
  "{弟|おとうと}が{私|わたし}のカメラを＿しまいました。",
  ["こわして", "こわれて", "われて"],
  "Mon petit frère a cassé mon appareil photo.",
  "**カメラを** : transitif **こわす** (casser quelque chose) ; こわれる (tomber en panne) et われる (se briser) ne prennent pas を. "
  "**〜てしまう** : c'est fait, et c'est regrettable.",
  ["こわす / こわれる", "〜てしまう"])

R(50, ["v4-49"], DEUX,
  "{四月|しがつ}になって、だんだん＿なって＿。",
  [["あたたかく", "きました"],
   ["あたたかい", "きました"],
   ["あたたかく", "みました"],
   ["あたたかに", "きました"]],
  "On est en avril, il commence peu à peu à faire doux.",
  "Adjectif en い + なる : **あたたか〜く〜なる**. **だんだん〜てくる** = un changement qui arrive peu à peu jusqu'à maintenant. "
  "〜てみる (essayer) n'a pas de sens pour la météo.",
  ["だんだん", "〜くなる", "〜てくる / 〜てみる"])

R(51, ["v4-49"], UN,
  "りょうりを＿ないで、ぜんぶ{食|た}べてください。",
  ["のこさ", "のこら", "のこして"],
  "Ne laisse rien, mange tout.",
  "**りょうりを** : transitif **のこす** (laisser) → forme en ない : のこさない → **〜ないで** (sans…). "
  "のこる (rester) ne prend pas を. のこしてないで n'existe pas.",
  ["のこる / のこす", "〜ないで"])

R(52, ["v4-49"], UN,
  "{六人|ろくにん}に{二|ふた}つずつあげたいのですが、ケーキが{十|とお}しかないので、＿。",
  ["{足|た}りません", "{足|た}ります", "{十分|じゅうぶん}です"],
  "Je veux en donner deux à chacune des six personnes, mais il n'y a que dix gâteaux, ça ne suffit pas.",
  "**〜ずつ** = … chacun : 6 × 2 = 12 gâteaux. **〜しかない** = il n'y a que dix. Donc **{足|た}りません**. "
  "{足|た}ります et {十分|じゅうぶん}です (c'est assez) contredisent le calcul.",
  ["〜ずつ", "〜しかない", "{足|た}りる"])

R(53, ["v4-49", "v4-55"], UN,
  "{三十分|さんじゅっぷん}も{待|ま}って、＿バスが{来|き}ました。",
  ["やっと", "なかなか", "もうすぐ", "ずいぶん"],
  "Après avoir attendu trente bonnes minutes, le bus est enfin arrivé.",
  "Après une longue attente, ça arrive enfin : **やっと** + passé. "
  "なかなか demande un négatif (なかなか{来|き}ませんでした). もうすぐ (bientôt) ne va pas avec un passé. ずいぶん (très) ne qualifie pas une arrivée.",
  ["やっと", "なかなか〜ない", "durée + も"])

R(54, ["v4-49"], UN,
  "{日本|にほん}に{来|き}て{一か月|いっかげつ}です。{日本語|にほんご}の{新聞|しんぶん}は、まだ＿{読|よ}めません。",
  ["ほとんど", "だんだん", "ちょうど", "ずいぶん"],
  "Ça fait un mois que je suis au Japon. Je ne peux encore presque pas lire les journaux en japonais.",
  "**ほとんど + négatif** = presque pas. だんだん (peu à peu) décrit un changement, pas une impossibilité. "
  "ちょうど (juste) et ずいぶん (très) ne vont pas avec un potentiel négatif.",
  ["ほとんど〜ない", "まだ + négatif", "potentiel"])

R(55, ["v4-50", "v4-51"], UN,
  "{会議|かいぎ}に＿ように、タクシーで{行|い}きました。",
  ["{間|ま}に{合|あ}う", "{間|ま}に{合|あ}わない", "{間|ま}に{合|あ}った"],
  "J'ai pris un taxi pour arriver à temps à la réunion.",
  "**〜ように** (pour que) se met après la forme du dictionnaire ou en ない : on prend un taxi pour **arriver à temps**. "
  "{間|ま}に{合|あ}わないように dirait « pour être en retard ». Pas de forme passée devant ように.",
  ["{間|ま}に{合|あ}う", "〜ように (but)"])

R(56, ["v4-50"], DEUX,
  "じこの＿、{電車|でんしゃ}が{三十分|さんじゅっぷん}＿。",
  [["ため", "おくれました"],
   ["ため", "おくりました"],
   ["ので", "おくれました"],
   ["ため", "おくらせました"]],
  "À cause d'un accident, le train a eu trente minutes de retard.",
  "Cause (écrit, annonces) : **nom + のため**. ので se met après un verbe ou après な : じこ**な**ので, jamais じこのので. "
  "Être en retard : **おくれる** ; おくる = envoyer, おくらせる = retarder quelque chose.",
  ["〜のため (cause)", "おくれる"])

R(57, ["v4-50"], DEUX,
  "つぎの{駅|えき}＿{急行|きゅうこう}＿{乗|の}りかえてください。",
  [["で", "に"],
   ["に", "で"],
   ["を", "に"],
   ["で", "を"]],
  "Changez pour l'express à la prochaine gare.",
  "Le lieu où on change : **で** (action). Le train qu'on prend : **〜に{乗|の}りかえる** (comme 〜に{乗|の}る).",
  ["〜で{乗|の}りかえる", "〜に{乗|の}りかえる"])

R(58, ["v4-50"], UN,
  "{朝|あさ}の{電車|でんしゃ}はいつも＿いるので、{一本|いっぽん}{早|はや}い{電車|でんしゃ}に{乗|の}ります。",
  ["こんで", "{空|す}いて", "こみて"],
  "Le train du matin est toujours bondé, alors je prends celui d'avant.",
  "Prendre un train plus tôt pour éviter la foule → le train est **bondé** : こむ + 〜ている = **こんでいる** (groupe 1 : こ**んで**). "
  "{空|す}いている (peu de monde) n'est pas une raison de partir plus tôt.",
  ["こむ / {空|す}く", "〜ている (état)", "〜ので"])

R(59, ["v4-50"], UN,
  "しんごうが{赤|あか}のときに、{道|みち}を＿のはあぶないです。",
  ["わたる", "わたって", "わたり"],
  "C'est dangereux de traverser la rue quand le feu est rouge.",
  "**〜のは〜です** : のは transforme le verbe en nom (« le fait de traverser »), il faut la forme **du dictionnaire** : わたるのは. "
  "Ni la forme en て ni le radical ne se mettent devant の.",
  ["〜のは (nominalisation)", "あぶない", "しんごう"])


# ---------------------------------------------------------------- bloc 11 (leçons 51 à 55)
R(60, ["v4-51"], DEUX,
  "{兄|あに}は{銀行|ぎんこう}＿つとめて＿。",
  [["に", "います"],
   ["を", "います"],
   ["に", "あります"]],
  "Mon grand frère travaille dans une banque.",
  "**〜につとめる** = travailler pour (une entreprise) : particule **に**. "
  "Situation qui dure : **〜ている** (つとめています). 〜てある décrit le résultat d'une action faite sur un objet, pas un emploi.",
  ["〜につとめる", "〜ている"])

R(61, ["v4-51", "v4-80"], UN,
  "{部長|ぶちょう}は{今|いま}、しゅっちょう＿で、{会社|かいしゃ}にいません。",
  ["{中|ちゅう}", "{目|め}", "{料|りょう}"],
  "Le chef est en voyage d'affaires en ce moment, il n'est pas au bureau.",
  "**nom + {中|ちゅう}** = en cours de … : しゅっちょう{中|ちゅう}. **で** donne ici la raison de l'absence. "
  "〜{目|め} (rang) et 〜{料|りょう} (frais) n'ont pas de sens avec しゅっちょう.",
  ["〜{中|ちゅう}", "で (raison)", "しゅっちょう"])

R(62, ["v4-51"], UN,
  "{今日|きょう}は{仕事|しごと}が{多|おお}いので、ざんぎょうし＿。",
  ["なければなりません", "なくてもいいです", "てはいけません", "ないでください"],
  "Aujourd'hui, j'ai beaucoup de travail, je dois faire des heures supplémentaires.",
  "Beaucoup de travail → obligation : **〜なければなりません**. "
  "なくてもいい (pas besoin), てはいけない (interdit) et ないでください (s'il vous plaît, ne … pas) contredisent la raison.",
  ["〜なければならない", "〜ので", "ざんぎょう"])

R(63, ["v4-51"], UN,
  "{会議|かいぎ}の{前|まえ}に、しりょうをコピーして＿ください。",
  ["おいて", "あって", "いて"],
  "Avant la réunion, fais des photocopies des documents, s'il te plaît.",
  "Faire **à l'avance** en vue de quelque chose : **〜ておく** → コピーしておいてください. "
  "〜てある (résultat visible) ne se met pas à l'impératif poli. コピーしていてください veut dire « reste en train de photocopier ».",
  ["〜ておく", "〜の{前|まえ}に"])

R(64, ["v4-51", "v4-74"], UN,
  "{父|ちち}は{来年|らいねん}、{会社|かいしゃ}を＿つもりです。",
  ["やめる", "やめた", "やめて"],
  "Mon père compte quitter son entreprise l'an prochain.",
  "**〜つもり** (intention) se met après la forme **du dictionnaire** : やめるつもり. "
  "やめたつもり veut dire « croire avoir quitté » : faux avec {来年|らいねん}. やめる + を = quitter (un travail).",
  ["〜つもり", "やめる"])

R(65, ["v4-52"], UN,
  "{試験|しけん}にごうかく＿、{毎日|まいにち}{勉強|べんきょう}しています。",
  ["できるように", "できるために", "できたように"],
  "J'étudie tous les jours pour pouvoir réussir l'examen.",
  "Après un **potentiel** (できる) ou un verbe qu'on ne contrôle pas, le but s'exprime avec **〜ように**, pas ために. "
  "Devant ように, pas de forme passée.",
  ["〜ように / 〜ために", "ごうかくする", "potentiel"])

R(66, ["v4-52"], UN,
  "{大学|だいがく}を＿から、{日本|にほん}にりゅうがくしたいです。",
  ["そつぎょうして", "そつぎょうする", "そつぎょうし"],
  "Après avoir fini l'université, je veux aller étudier au Japon.",
  "**〜てから** = après avoir … : forme en て + から. そつぎょうするから dirait « parce que je termine », et le radical seul ne se combine pas avec から.",
  ["〜てから", "そつぎょう / りゅうがく", "〜たい"])

R(67, ["v4-52"], UN,
  "{明日|あした}の{授業|じゅぎょう}の＿を、{今日|きょう}しておきます。",
  ["よしゅう", "ふくしゅう", "そつぎょう"],
  "Aujourd'hui, je prépare le cours de demain.",
  "Travailler un cours **avant** qu'il ait lieu : **よしゅう** ; ふくしゅう, c'est réviser **après** le cours. "
  "**〜ておく** = faire à l'avance, ce qui va avec よしゅう.",
  ["よしゅう / ふくしゅう", "〜ておく"])

R(68, ["v4-52", "v4-55"], DEUX,
  "{今月|こんげつ}の{試験|しけん}は、{先月|せんげつ}＿ずっといい＿でした。",
  [["より", "てん"],
   ["ほど", "てん"],
   ["より", "せいと"],
   ["まで", "てん"]],
  "À l'examen de ce mois-ci, j'ai eu une bien meilleure note que le mois dernier.",
  "**Aより ずっと〜** = bien plus … que A. ほど ne s'emploie qu'avec un négatif. "
  "La note d'un examen : **てん** ; せいと (élève) n'a pas de sens ici.",
  ["より + ずっと", "てん"])

R(69, ["v4-52"], UN,
  "{大学|だいがく}では、{日本|にほん}のれきし＿{研究|けんきゅう}しています。",
  ["について", "にとって", "によって"],
  "À l'université, je fais des recherches sur l'histoire du Japon.",
  "Le sujet d'une recherche, d'un exposé : **〜について** (au sujet de). "
  "〜にとって = pour (du point de vue de) ; 〜によって = selon, par.",
  ["〜について", "{研究|けんきゅう}する", "れきし"])

R(70, ["v4-53", "v4-51"], UN,
  "{田中|たなか}さんに、しりょうをコピーする＿たのみました。",
  ["ように", "ために", "ので"],
  "J'ai demandé à M. Tanaka de photocopier les documents.",
  "Demander à quelqu'un **de faire** quelque chose : **〜ようにたのむ**. "
  "ために dirait que c'est moi qui demande « pour photocopier », ので en ferait une cause.",
  ["〜ようにたのむ", "しりょう"])

R(71, ["v4-53"], DEUX,
  "{友|とも}だちにパーティーに＿が、{用事|ようじ}があったので＿。",
  [["さそわれました", "ことわりました"],
   ["さそいました", "ことわりました"],
   ["さそわれました", "ことわられました"],
   ["さそわれました", "たのみました"]],
  "Un ami m'a invité à une fête, mais j'avais quelque chose de prévu, alors j'ai refusé.",
  "**{友|とも}だちに** + passif : c'est l'ami qui invite, moi qui suis invité → **さそわれました**. "
  "J'avais un empêchement → **ことわる** (refuser poliment). ことわられる (passif) : on m'aurait refusé ; たのむ (demander) n'a pas de sens.",
  ["passif", "ことわる", "〜が (mais)"])

R(72, ["v4-53", "v4-51"], UN,
  "{部長|ぶちょう}に、{会議|かいぎ}は{三時|さんじ}からだと＿おいてください。",
  ["つたえて", "つたわって", "{知|し}って"],
  "Dis au chef, s'il te plaît, que la réunion est à trois heures.",
  "Transmettre un message : **〜に〜とつたえる** (transitif) + **〜ておく**. "
  "つたわる (le message passe tout seul) ne prend pas de complément. {知|し}っておく (prendre connaissance) n'a pas de destinataire に.",
  ["つたえる / つたわる", "〜と (citation)", "〜ておく"])

R(73, ["v4-53"], UN,
  "まちがえたのは{私|わたし}なので、{私|わたし}が＿。",
  ["あやまります", "あやまられます", "ことわります", "たのみます"],
  "C'est moi qui me suis trompé, alors c'est moi qui vais m'excuser.",
  "C'est ma faute → **あやまる** (s'excuser). あやまられる (passif) : on s'excuserait auprès de moi. "
  "ことわる (refuser) et たのむ (demander) ne répondent pas à une erreur. **〜のは〜なので** met l'accent sur « moi ».",
  ["あやまる", "〜のは〜だ (mise en relief)", "passif"])

R(74, ["v4-53"], DEUX,
  "{先週|せんしゅう}メールを{送|おく}ったのに、まだ＿が＿。",
  [["へんじ", "{来|き}ません"],
   ["へんじ", "{来|き}ます"],
   ["あいさつ", "{来|き}ません"],
   ["へんじ", "しません"]],
  "J'ai envoyé un mail la semaine dernière, et pourtant je n'ai toujours pas de réponse.",
  "**〜のに** + **まだ** annoncent un négatif : la réponse n'est **pas encore** arrivée → へんじが{来|き}ません. "
  "あいさつ (salutation) n'est pas ce qu'on attend d'un mail. へんじがする ne se dit pas.",
  ["へんじ", "〜のに", "まだ + négatif"])

R(75, ["v4-54"], UN,
  "{来年|らいねん}の{春|はる}、{日本|にほん}へ{行|い}く＿です。もうきっぷも{買|か}いました。",
  ["よてい", "ばかり", "ところ"],
  "Je dois partir au Japon au printemps prochain. J'ai déjà acheté le billet.",
  "Un projet fixé (billet acheté) : **forme du dictionnaire + よていです**. "
  "{行|い}くところ = sur le point de partir (maintenant), faux avec {来年|らいねん}. ばかり se met après la forme en た (〜たばかり).",
  ["よてい", "〜ところ / 〜ばかり"])

R(76, ["v4-54"], DEUX,
  "{友|とも}だちと{会|あ}う＿をしていた＿、すっかりわすれてしまいました。",
  [["やくそく", "のに"],
   ["よやく", "のに"],
   ["やくそく", "ので"],
   ["やくそく", "から"]],
  "J'avais rendez-vous avec un ami, et pourtant j'ai complètement oublié.",
  "Un rendez-vous avec quelqu'un : **やくそく** ; よやく est une réservation (hôtel, restaurant). "
  "Oublier **malgré** le rendez-vous : **〜のに**. ので et から feraient du rendez-vous la cause de l'oubli.",
  ["やくそく / よやく", "〜のに", "すっかり"])

R(77, ["v4-54"], "Tu parles à un client. Complète la phrase.",
  "{来週|らいしゅう}の{月曜日|げつようび}は、ご＿がよろしいですか。",
  ["{都合|つごう}", "よてい", "{用意|ようい}"],
  "Lundi prochain, cela vous conviendrait-il ?",
  "Demander poliment si un moment convient : **ご{都合|つごう}がよろしいですか** (都合がいい, en très poli). "
  "よていがいい, {用意|ようい}がいい ne veulent pas dire « être disponible ».",
  ["{都合|つごう}", "ご〜 / よろしい (poli)"])

R(78, ["v4-54"], UN,
  "＿{田中|たなか}さんから{電話|でんわ}がありましたよ。{五分|ごふん}ぐらい{前|まえ}です。",
  ["さっき", "この{間|あいだ}", "さいきん", "{今度|こんど}"],
  "M. Tanaka t'a appelé tout à l'heure. Il y a environ cinq minutes.",
  "Il y a quelques minutes : **さっき**. この{間|あいだ} = l'autre jour (il y a quelques jours), さいきん = ces derniers temps, "
  "{今度|こんど} = la prochaine fois : aucun ne va avec « il y a cinq minutes ».",
  ["さっき / この{間|あいだ} / さいきん", "passé"])

R(79, ["v4-54"], DEUX,
  "ホテルの＿をキャンセルしたいのですが、{電話|でんわ}し＿か。",
  [["よやく", "なければなりません"],
   ["やくそく", "なければなりません"],
   ["よやく", "てはいけません"]],
  "Je voudrais annuler ma réservation d'hôtel : est-ce que je dois téléphoner ?",
  "Hôtel → **よやく** (réservation) ; やくそく est une promesse entre personnes. "
  "Je demande si c'est **obligatoire** : **〜なければなりませんか**. 〜てはいけませんか demande si c'est interdit : bizarre pour un appel.",
  ["よやく / やくそく", "〜なければならない", "キャンセル"])

R(80, ["v4-55"], DEUX,
  "{日本|にほん}に{来|き}たら、＿{京都|きょうと}へ{行|い}って＿。",
  [["ぜひ", "みてください"],
   ["ぜひ", "みません"],
   ["なかなか", "みてください"]],
  "Si tu viens au Japon, va absolument voir Kyoto.",
  "**ぜひ** (absolument) va avec une invitation ou un souhait : **〜てみてください** (essaie de…). "
  "ぜひ ne se combine pas avec un négatif. なかなか demande un négatif et ne va pas avec une demande.",
  ["ぜひ", "〜てみる", "〜たら"])

R(81, ["v4-55", "v4-61"], DEUX,
  "＿{雨|あめ}が{降|ふ}っ＿、{試合|しあい}は{来週|らいしゅう}にします。",
  [["もし", "たら"],
   ["もし", "ても"],
   ["きっと", "たら"],
   ["もし", "て"]],
  "S'il pleut, on reporte le match à la semaine prochaine.",
  "**もし〜たら** = si (hypothèse). もし〜ても (même si) rend la phrase illogique : on ne reporte pas « même s'il pleut ». "
  "きっと (sûrement) ne s'emploie pas avec 〜たら. {降|ふ}って seul n'exprime pas la condition.",
  ["もし〜たら", "〜ても", "〜にする"])

R(82, ["v4-55"], UN,
  "もう{十時|じゅうじ}ですね。＿{帰|かえ}りましょうか。",
  ["そろそろ", "やっと", "とうとう", "ずっと"],
  "Il est déjà dix heures. On ne rentrerait pas ?",
  "**そろそろ** = il est bientôt temps : parfait avec une proposition (〜ましょうか). "
  "やっと et とうとう (enfin, finalement) racontent un résultat, avec un passé. ずっと (tout le temps) ne va pas avec un départ.",
  ["そろそろ", "〜ましょうか"])

R(83, ["v4-55"], UN,
  "{雨|あめ}が{降|ふ}ると{思|おも}っていましたが、＿{降|ふ}ってきました。",
  ["やっぱり", "しっかり", "かならず", "ぜひ"],
  "Je pensais qu'il allait pleuvoir, et effectivement il s'est mis à pleuvoir.",
  "Ce qu'on avait prévu arrive : **やっぱり** (comme je le pensais). "
  "しっかり (solidement), かならず (sans faute) et ぜひ (absolument) ne confirment pas une prévision. 〜てくる : ça commence.",
  ["やっぱり", "〜てくる", "〜と{思|おも}う"])

R(84, ["v4-55"], DEUX,
  "くだもの＿{中|なか}で、＿りんごが{好|す}きです。",
  [["の", "{特|とく}に"],
   ["の", "ぜひ"],
   ["が", "{特|とく}に"],
   ["の", "きっと"]],
  "Parmi les fruits, j'aime surtout les pommes.",
  "**〜の{中|なか}で** = parmi … ; **{特|とく}に** = surtout, en particulier. "
  "ぜひ (absolument) sert aux souhaits, きっと (sûrement) aux suppositions : ni l'un ni l'autre ne dit une préférence.",
  ["〜の{中|なか}で", "{特|とく}に"])


# ---------------------------------------------------------------- bloc 12 (leçons 56 à 60)
R(85, ["v4-56"], UN,
  "{白|しろ}いシャツがコーヒーで＿しまいました。",
  ["よごれて", "よごして", "きたなくて"],
  "Ma chemise blanche s'est tachée avec le café.",
  "**シャツが** : elle se salit toute seule → intransitif **よごれる** + 〜てしまう (c'est regrettable). "
  "よごす (salir quelque chose) demande を. きたない est un adjectif : きたなくてしまう n'existe pas.",
  ["よごれる / よごす", "〜てしまう", "で (cause)"])

R(86, ["v4-56"], DEUX,
  "{使|つか}ったどうぐは、{引|ひ}き{出|だ}し＿しまって＿。",
  [["に", "おいてください"],
   ["を", "おいてください"],
   ["で", "おいてください"]],
  "Range les outils que tu as utilisés dans le tiroir, s'il te plaît.",
  "Ranger **dans** un endroit : **〜にしまう** (comme 〜に{入|い}れる) ; を marque déjà どうぐ, で est le lieu d'une action. "
  "**〜ておく** : faire pour que ce soit en ordre ensuite.",
  ["〜にしまう", "〜ておく"])

R(87, ["v4-56"], UN,
  "テレビがこわれたので、{電気屋|でんきや}さんに＿もらいました。",
  ["しゅうりして", "しゅうりされて", "しゅうりしに"],
  "La télé est tombée en panne, je l'ai fait réparer par l'électricien.",
  "Faire faire un travail par quelqu'un : **〜に〜てもらう** (forme en て). "
  "Le passif しゅうりされて et しゅうりしに (pour réparer) ne se combinent pas avec もらう.",
  ["しゅうりする", "〜てもらう"])

R(88, ["v4-56"], UN,
  "もえるごみは{火曜日|かようび}に{出|だ}してください。{月曜日|げつようび}に＿はいけません。",
  ["{出|だ}して", "{出|だ}さなくて", "{出|だ}しても", "{出|で}て"],
  "Les déchets combustibles se sortent le mardi. Il ne faut pas les sortir le lundi.",
  "Interdiction : **〜てはいけない** → {出|だ}してはいけません. {出|だ}さなくてはいけない voudrait dire « il faut les sortir lundi » : contraire de la règle. "
  "〜てもはいけない n'existe pas. {出|で}る (sortir soi-même) n'a pas d'objet.",
  ["〜てはいけない / 〜なくてはいけない", "もえるごみ", "{出|だ}す / {出|で}る"])

R(89, ["v4-56"], UN,
  "{部屋|へや}を＿から、{出|で}かけなさい。",
  ["かたづけて", "かたづいて", "かたづける"],
  "Range ta chambre avant de sortir.",
  "**〜てから** = après avoir … : forme en て. **{部屋|へや}を** : transitif **かたづける** ; かたづく (c'est rangé) ne prend pas を. "
  "**〜なさい** = ordre (parent → enfant).",
  ["かたづける", "〜てから", "〜なさい"])

R(90, ["v4-57"], UN,
  "このお{店|みせ}では、カード＿はらえません。げんきんだけです。",
  ["で", "を", "に"],
  "Dans ce magasin, on ne peut pas payer par carte. Seulement en espèces.",
  "Le moyen de paiement : **で** (カードではらう). はらえる est le potentiel de はらう. "
  "カードをはらう voudrait dire « payer la carte » ; に n'indique pas le moyen.",
  ["で (moyen)", "potentiel", "〜だけ"])

R(91, ["v4-57", "v4-65"], UN,
  "{人気|にんき}のケーキは、もう＿になってしまいました。",
  ["{売|う}り{切|き}れ", "{売|う}れ", "{売|う}って"],
  "Le gâteau le plus populaire est déjà épuisé.",
  "**{売|う}り{切|き}れ** est un nom (épuisé) → nom + **になる** + 〜てしまう. "
  "{売|う}れ (radical) et {売|う}って ne se mettent pas devant になる.",
  ["{売|う}り{切|き}れ", "nom + になる", "〜てしまう"])

R(92, ["v4-57", "v4-72"], "Un vendeur parle à une cliente. Complète la phrase.",
  "プレゼントですか。おつつみ＿か。",
  ["しましょう", "になりましょう", "させましょう"],
  "C'est pour offrir ? Voulez-vous que je fasse un paquet cadeau ?",
  "Le vendeur propose de faire quelque chose **pour** la cliente : modestie **お + radical + する** → おつつみしましょうか. "
  "お〜になる est le respect : pour ce que fait la cliente. させる (faire faire) n'a pas de sens ici.",
  ["お〜する (modestie)", "つつむ", "〜ましょうか"])

R(93, ["v4-57"], UN,
  "{車|くるま}を{買|か}う＿、{毎月|まいつき}ちょきんしています。",
  ["ために", "のに", "ながら"],
  "J'économise tous les mois pour acheter une voiture.",
  "But volontaire : **forme du dictionnaire + ために**. のに (pourtant) et ながら (en même temps) ne donnent pas de but.",
  ["〜ために (but)", "ちょきんする"])

R(94, ["v4-57", "v4-66"], DEUX,
  "{電気|でんき}＿が{高|たか}くなったので、エアコンをあまり{使|つか}わない＿しています。",
  [["{代|だい}", "ように"],
   ["{代|だい}", "ために"],
   ["ねだん", "ように"],
   ["{代|だい}", "そうに"]],
  "La facture d'électricité a augmenté, alors je fais attention à peu utiliser la clim.",
  "Ce qu'on paie pour un service : **〜{代|だい}** ({電気代|でんきだい}) ; ねだん est le prix d'un objet. "
  "**〜ないようにしている** = faire attention à ne pas…. ために et そうに ne forment pas cette expression.",
  ["〜{代|だい}", "〜ようにする"])

R(95, ["v4-58"], UN,
  "{台所|だいどころ}から、カレーのいい＿がしてきました。",
  ["におい", "{味|あじ}", "{音|おと}"],
  "Une bonne odeur de curry est arrivée de la cuisine.",
  "Ce qui vient de la cuisine jusqu'à nous : une **odeur** → **においがする** + 〜てくる. "
  "{味|あじ} (le goût) se sent dans la bouche, pas de loin. Un curry ne fait pas de « bon bruit ».",
  ["〜がする", "におい / {味|あじ}", "〜てくる"])

R(96, ["v4-58"], UN,
  "ゆでたまごの{作|つく}り{方|かた}：たまごを{水|みず}から{十分|じゅっぷん}ぐらい＿、からをむきます。",
  ["ゆでて", "やいて", "いためて"],
  "Recette des œufs durs : faire cuire les œufs une dizaine de minutes dans l'eau, puis les écaler.",
  "Cuire **dans l'eau** : **ゆでる**. やく (griller) et いためる (faire sauter) ne se font pas dans l'eau. "
  "La forme en て enchaîne les étapes d'une recette ; 〜{方|かた} = la manière de faire.",
  ["ゆでる / やく / いためる", "〜{方|かた}", "forme en て (étapes)"])

R(97, ["v4-58", "v4-80"], UN,
  "このコーヒーは＿すぎて、{飲|の}めません。さとうを{入|い}れてもいいですか。",
  ["にが", "にがい", "あま"],
  "Ce café est trop amer, je ne peux pas le boire. Je peux mettre du sucre ?",
  "Adjectif en い + **すぎる** : on enlève い → にが**すぎる**. "
  "Il veut du sucre : le café est **amer**, pas trop sucré (あますぎる).",
  ["〜すぎる", "にがい", "〜てもいいですか"])

R(98, ["v4-58"], UN,
  "{食事|しょくじ}を＿ながら、ゆっくり{話|はな}しましょう。",
  ["し", "して", "する"],
  "Parlons tranquillement en mangeant.",
  "**〜ながら** (en même temps que) se met après le **radical** (forme en ます sans ます) : {食事|しょくじ}し**ながら**.",
  ["〜ながら", "{食事|しょくじ}する"])

R(99, ["v4-59"], UN,
  "{国|くに}の{母|はは}から、こづつみが＿。",
  ["とどきました", "とどけました", "とどいました"],
  "J'ai reçu un colis de ma mère restée au pays.",
  "**こづつみが** : le colis arrive tout seul → intransitif **とどく** (groupe 1 : とど**きました**). "
  "とどける (livrer) demande quelqu'un qui livre et を.",
  ["とどく / とどける", "〜から (provenance)"])

R(100, ["v4-59", "v4-77"], UN,
  "{試験|しけん}をうける{人|ひと}は、{五日|いつか}＿もうしこまなければなりません。",
  ["までに", "まで", "の{間|あいだ}"],
  "Ceux qui passent l'examen doivent s'inscrire avant le 5.",
  "Une **date limite** pour une action ponctuelle : **〜までに**. まで (jusqu'à) s'emploie pour une action qui dure jusqu'à ce moment. "
  "**〜なければならない** = obligation.",
  ["〜までに / 〜まで", "〜なければならない", "もうしこむ"])

R(101, ["v4-59"], DEUX,
  "この{用紙|ようし}に{名前|なまえ}を＿、さんばんの{窓口|まどぐち}へ＿ください。",
  [["{書|か}いて", "{出|だ}して"],
   ["{書|か}いて", "{出|だ}させて"],
   ["{書|か}いて", "{出|だ}すて"]],
  "Écrivez votre nom sur ce formulaire et déposez-le au guichet numéro 3.",
  "Deux actions à la suite : **forme en て**. Remettre un document : **{出|だ}す** → {出|だ}してください. "
  "{出|だ}させて (faites-moi déposer) n'a pas de sens ; {出|だ}すて n'existe pas.",
  ["forme en て", "〜てください", "{用紙|ようし} / {窓口|まどぐち}"])

R(102, ["v4-59", "v4-45"], UN,
  "{道|みち}でさいふをひろったので、けいさつに＿。",
  ["とどけました", "とどきました", "とどけられました"],
  "J'ai trouvé un portefeuille dans la rue, alors je l'ai rapporté à la police.",
  "C'est moi qui apporte la chose : transitif **とどける** (rapporter, déposer). "
  "とどく (arriver) n'a pas de sujet humain qui agit. Le passif とどけられる dirait que c'est moi qu'on a rapporté.",
  ["とどける / とどく", "ひろう"])

R(103, ["v4-59"], UN,
  "{明日|あした}までにとどけたい＿、そくたつで{送|おく}ったほうがいいですよ。",
  ["なら", "のに", "ても"],
  "Si tu veux que ça arrive avant demain, tu ferais mieux de l'envoyer en express.",
  "**〜なら** reprend la situation de l'autre pour donner un conseil (« si c'est le cas… »). "
  "のに (pourtant) et ても (même si) rendent le conseil illogique.",
  ["〜なら", "〜たほうがいい", "そくたつ"])

R(104, ["v4-60"], DEUX,
  "A：{頭|あたま}がいたいんです。　B：＿、{今日|きょう}は{早|はや}く{帰|かえ}っ＿どうですか。",
  [["それなら", "たら"],
   ["それで", "たら"],
   ["それなら", "ても"],
   ["ところで", "たら"]],
  "A : J'ai mal à la tête. B : Dans ce cas, pourquoi ne pas rentrer tôt aujourd'hui ?",
  "**それなら** = dans ce cas (on réagit à ce que l'autre vient de dire). それで raconte une suite, ところで change de sujet. "
  "Conseil : **〜たらどうですか** ; 〜てもどうですか n'existe pas.",
  ["それなら", "〜たらどうですか"])

R(105, ["v4-60", "v4-73"], UN,
  "{試験|しけん}、おつかれさまでした。＿、{来週|らいしゅう}の{旅行|りょこう}のことですが…",
  ["ところで", "それで", "それに", "たとえば"],
  "Bravo pour l'examen, tu as bien travaillé. Au fait, à propos du voyage de la semaine prochaine…",
  "On **change de sujet** : **ところで** (au fait). それで (du coup), それに (en plus) et たとえば (par exemple) continuent le même sujet.",
  ["ところで", "おつかれさまでした"])

R(106, ["v4-60"], UN,
  "{説明|せつめい}を{二|に}かい{聞|き}いても、＿{分|わ}かりませんでした。",
  ["ちっとも", "かなり", "もちろん", "なるべく"],
  "Même après avoir écouté l'explication deux fois, je n'ai rien compris du tout.",
  "**ちっとも + négatif** = pas du tout. かなり (plutôt), もちろん (bien sûr) et なるべく (autant que possible) ne renforcent pas un négatif. "
  "**〜ても** = même si / même après.",
  ["ちっとも〜ない", "〜ても"])

R(107, ["v4-60"], DEUX,
  "{体|からだ}のために、＿エレベーターを{使|つか}わない＿しています。",
  [["なるべく", "ように"],
   ["なるべく", "ために"],
   ["ちっとも", "ように"]],
  "Pour ma santé, j'évite autant que possible de prendre l'ascenseur.",
  "**なるべく** (autant que possible) + **〜ないようにしている** (faire attention à ne pas). "
  "ちっとも demande un négatif simple (ちっとも{使|つか}わない), pas un effort. ために ne forme pas l'expression 〜ようにする.",
  ["なるべく", "〜ようにする"])

R(108, ["v4-60"], UN,
  "このレストランは{安|やす}いし、＿おいしいです。",
  ["それに", "しかし", "それで", "それなら"],
  "Ce restaurant est bon marché, et en plus il est bon.",
  "**〜し、それに** = et en plus (on ajoute un autre point positif). しかし marque une opposition, "
  "それで une conséquence, それなら une réaction à ce que l'autre dit.",
  ["〜し", "それに"])


# ---------------------------------------------------------------- bloc 13 (leçons 61 à 65)
R(109, ["v4-61", "v4-46"], UN,
  "{私|わたし}のしゅみは、{古|ふる}いまんがを{集|あつ}める＿です。",
  ["こと", "もの", "ところ"],
  "Mon passe-temps, c'est de collectionner de vieux mangas.",
  "Pour dire **ce qu'on fait** comme loisir : **しゅみは + verbe + ことです** (こと transforme l'action en nom). "
  "もの (une chose) et ところ (un endroit) ne désignent pas une activité.",
  ["しゅみは〜ことだ", "{集|あつ}める"])

R(110, ["v4-61"], DEUX,
  "{弟|おとうと}は{日本|にほん}のれきし＿きょうみ＿あります。",
  [["に", "が"],
   ["を", "が"],
   ["に", "を"],
   ["が", "に"]],
  "Mon petit frère s'intéresse à l'histoire du Japon.",
  "Expression fixe : **〜にきょうみがある** (avoir de l'intérêt **pour** …). L'intérêt « existe » : が avec ある ; を ne va pas avec ある.",
  ["〜にきょうみがある", "れきし"])

R(111, ["v4-61"], DEUX,
  "{休|やす}みの{日|ひ}は、おまつりを＿、つりをし＿します。",
  [["{見物|けんぶつ}したり", "たり"],
   ["{見物|けんぶつ}して", "たり"],
   ["{見物|けんぶつ}したり", "て"]],
  "Les jours de congé, je vais voir des fêtes, je vais à la pêche, ce genre de choses.",
  "Donner des exemples d'activités : **〜たり〜たりする**, avec たり **aux deux** verbes. "
  "Mélanger て et たり ne forme pas l'expression.",
  ["〜たり〜たりする", "{見物|けんぶつ}する / つり"])

R(112, ["v4-61", "v4-63"], DEUX,
  "{明日|あした}、{晴|は}れ＿、ハイキングに{行|い}く＿です。",
  [["たら", "つもり"],
   ["ても", "つもり"],
   ["たら", "ため"],
   ["ば", "つもり"]],
  "Demain, s'il fait beau, j'ai l'intention d'aller faire une randonnée.",
  "**〜たら** = s'il… (condition). 〜ても (même si) rend la phrase illogique. "
  "**〜つもりです** = intention. 〜ためです exprime un but ou une cause. {晴|は}れる + ば donne {晴|は}れ**れ**ば, pas {晴|は}れば.",
  ["〜たら / 〜ば", "〜つもり"])

R(113, ["v4-61", "v4-80"], UN,
  "この{小説|しょうせつ}を{読|よ}み＿ら、かしてあげますね。",
  ["{終|お}わった", "{始|はじ}めた", "すぎた"],
  "Quand j'aurai fini de lire ce roman, je te le prêterai.",
  "On prête un livre **une fois fini** : radical + **{終|お}わる** + 〜たら. "
  "{読|よ}み{始|はじ}めたら (quand je commencerai à le lire) et {読|よ}みすぎたら (si je le lis trop) ne vont pas.",
  ["〜{終|お}わる", "〜たら", "〜てあげる"])

R(114, ["v4-62", "v4-61"], DEUX,
  "{京都|きょうと}では{旅館|りょかん}に{二|ふた}ばん＿、{有名|ゆうめい}なおてらを＿しました。",
  [["とまって", "{見物|けんぶつ}"],
   ["とめて", "{見物|けんぶつ}"],
   ["とまって", "{見送|みおく}り"]],
  "À Kyoto, j'ai passé deux nuits dans une auberge japonaise et j'ai visité des temples célèbres.",
  "Passer la nuit quelque part : **〜にとまる** (intransitif) ; とめる (garer, arrêter) demande を. "
  "Visiter en touriste : **{見物|けんぶつ}する**. {見送|みおく}る = accompagner quelqu'un qui part.",
  ["とまる / とめる", "{見物|けんぶつ}する"])

R(115, ["v4-62"], UN,
  "＿のきっぷを{買|か}うと、かたみちを{二|に}まい{買|か}うより{安|やす}いです。",
  ["おうふく", "かたみち", "{特急|とっきゅう}"],
  "Si on achète un aller-retour, c'est moins cher que deux allers simples.",
  "Comparer **un aller-retour** (おうふく) à deux allers simples (かたみち). "
  "**〜と** = si / quand (conséquence automatique) ; **〜より** = que (comparaison). {特急|とっきゅう} est un type de train.",
  ["おうふく / かたみち", "〜と (condition)", "〜より"])

R(116, ["v4-62"], UN,
  "{私|わたし}はまだ{一度|いちど}も{海外|かいがい}へ＿ことがありません。",
  ["{行|い}った", "{行|い}って", "{行|い}き"],
  "Je ne suis encore jamais allé à l'étranger.",
  "Expérience : **forme en た + ことがある** ; au négatif avec **{一度|いちど}も** = jamais. "
  "Ni la forme en て ni le radical ne se mettent devant こと.",
  ["〜たことがある", "{一度|いちど}も + négatif"])

R(117, ["v4-62", "v4-78"], DEUX,
  "{山|やま}の{上|うえ}から{見|み}た＿は、ほんとうに＿。",
  [["けしき", "すばらしかったです"],
   ["けしき", "すばらしいでした"],
   ["けしき", "あさかったです"],
   ["{天気|てんき}よほう", "すばらしかったです"]],
  "Le paysage vu du sommet de la montagne était vraiment magnifique.",
  "Ce qu'on voit d'en haut : **けしき**. Adjectif en い au passé poli : すばらし**かったです** (jamais 〜いでした). "
  "あさい (peu profond) ne qualifie pas un paysage.",
  ["けしき", "passé des adjectifs en い", "すばらしい"])

R(118, ["v4-62"], DEUX,
  "{東京駅|とうきょうえき}へ{行|い}きたい＿、{東京駅|とうきょうえき}＿のバスに{乗|の}ってください。",
  [["なら", "{行|ゆ}き"],
   ["のに", "{行|ゆ}き"],
   ["なら", "{中|ちゅう}"],
   ["ても", "{行|ゆ}き"]],
  "Si vous voulez aller à la gare de Tokyo, prenez le bus en direction de la gare de Tokyo.",
  "**〜なら** reprend le souhait de l'autre pour le conseiller. のに et ても rendent le conseil illogique. "
  "La destination d'un bus ou d'un train : **〜{行|ゆ}き**. 〜{中|ちゅう} = en cours de.",
  ["〜なら", "〜{行|ゆ}き"])

R(119, ["v4-63"], UN,
  "{天気|てんき}よほうによると、{明日|あした}は＿そうです。",
  ["{晴|は}れる", "{晴|は}れて", "{晴|は}れた"],
  "D'après la météo, il fera beau demain.",
  "**〜によると … そうだ** (on dit que) : forme simple + そうです. "
  "Pour {明日|あした}, forme non passée : {晴|は}れるそうです. {晴|は}れたそうです parlerait du passé.",
  ["〜によると〜そうだ", "{晴|は}れる", "{天気|てんき}よほう"])

R(120, ["v4-63"], UN,
  "{夜|よる}の{空|そら}に、ほしが＿のが{見|み}えます。",
  ["{光|ひか}っている", "{光|ひか}って", "{光|ひか}らせている"],
  "Dans le ciel de la nuit, on voit les étoiles briller.",
  "**〜のが{見|み}える** = on voit (quelque chose en train de se passer) : forme simple + の. "
  "Les étoiles brillent d'elles-mêmes : **{光|ひか}る** + 〜ている. {光|ひか}らせる (faire briller) demande quelqu'un.",
  ["〜のが{見|み}える", "{光|ひか}る + 〜ている"])

R(121, ["v4-63"], DEUX,
  "じしんが＿ら、あわてないで、つくえの{下|した}に＿ください。",
  [["おきた", "{入|はい}って"],
   ["おこした", "{入|はい}って"],
   ["おきた", "{入|い}れて"],
   ["おきる", "{入|はい}って"]],
  "En cas de tremblement de terre, ne paniquez pas et mettez-vous sous une table.",
  "Un séisme **se produit** : **じしんがおきる** (intransitif), et 〜たら se forme sur おきた. おこす (provoquer) demande を. "
  "Se mettre dessous soi-même : **{入|はい}る** ; {入|い}れる (mettre quelque chose) demande un objet.",
  ["おきる / おこす", "{入|はい}る / {入|い}れる", "〜たら"])

R(122, ["v4-63"], DEUX,
  "{空|そら}が＿きましたね。{雨|あめ}が{降|ふ}り＿です。",
  [["くもって", "そう"],
   ["くもらせて", "そう"],
   ["くもって", "よう"]],
  "Le ciel se couvre. On dirait qu'il va pleuvoir.",
  "Le ciel se couvre tout seul : **くもる** + 〜てくる (ça commence). "
  "Ce qu'on voit va arriver : **radical + そうだ** → {降|ふ}りそう. ようだ se met après une forme complète ({降|ふ}るようです).",
  ["くもる + 〜てくる", "〜そうだ (apparence)"])

R(123, ["v4-63", "v4-56"], UN,
  "{近所|きんじょ}で{火事|かじ}があって、{古|ふる}い{家|いえ}が{一|ひと}つ＿しまいました。",
  ["もえて", "もやして", "やいて"],
  "Il y a eu un incendie dans le quartier, et une vieille maison a brûlé.",
  "**{家|いえ}が** : la maison brûle → intransitif **もえる** + 〜てしまう. "
  "もやす (brûler quelque chose) et やく (faire griller) demandent を.",
  ["もえる / もやす", "{火事|かじ}", "〜てしまう"])

R(124, ["v4-64", "v4-74"], UN,
  "{日本|にほん}では、お{正月|しょうがつ}にじんじゃへ{行|い}く＿があります。",
  ["しゅうかん", "きそく", "けいけん", "ゆめ"],
  "Au Japon, on a l'habitude d'aller au sanctuaire au Nouvel An.",
  "Une coutume d'un pays : **しゅうかん**. きそく est un règlement obligatoire, けいけん une expérience vécue, ゆめ un rêve.",
  ["しゅうかん / きそく", "お{正月|しょうがつ} / じんじゃ"])

R(125, ["v4-64"], DEUX,
  "まだ＿を{着|き}た＿がないので、{一度|いちど}{着|き}てみたいです。",
  [["{着物|きもの}", "こと"],
   ["{着物|きもの}", "もの"],
   ["おてら", "こと"],
   ["{着物|きもの}", "ところ"]],
  "Je n'ai encore jamais porté de kimono, alors j'aimerais en porter un une fois.",
  "Ce qu'on porte : **{着物|きもの}** ({着|き}る). Expérience : **〜たことがない**. "
  "**〜てみたい** = avoir envie d'essayer.",
  ["{着物|きもの}", "〜たことがない", "〜てみたい"])

R(126, ["v4-64"], UN,
  "{日本|にほん}では、あいさつをする＿、よくおじぎをします。",
  ["とき", "のに", "まで"],
  "Au Japon, quand on se salue, on s'incline souvent.",
  "**〜とき** = quand (moment où l'on fait quelque chose). のに (pourtant) et まで (jusqu'à) ne vont pas.",
  ["〜とき", "おじぎ / あいさつ"])

R(127, ["v4-64"], UN,
  "むかし、この{町|まち}にはたくさんのおてらが＿そうです。",
  ["あった", "ある", "あって"],
  "Il paraît qu'autrefois, il y avait beaucoup de temples dans cette ville.",
  "**むかし** (autrefois) demande le passé : あった. **〜そうだ** (on dit que) se met après la forme simple.",
  ["むかし + passé", "〜そうだ (rumeur)"])

R(128, ["v4-64", "v4-72"], UN,
  "{部長|ぶちょう}のけっこんしきで、{私|わたし}たちはおいわいの{品物|しなもの}を＿。",
  ["さしあげました", "くださいました", "いただきました", "くれました"],
  "Au mariage du chef, nous lui avons offert un cadeau.",
  "C'est **nous** qui donnons à une personne respectée : modestie **さしあげる**. "
  "くださる et くれる : quelqu'un me donne ; いただく : je reçois.",
  ["さしあげる / いただく / くださる", "おいわい"])

R(129, ["v4-65"], UN,
  "{試合|しあい}にかてる＿、{毎日|まいにち}がんばっています。",
  ["ように", "ために", "のに"],
  "Je fais de mon mieux tous les jours pour pouvoir gagner le match.",
  "Après un **potentiel** (かてる), le but s'exprime avec **〜ように**, pas ために. のに (pourtant) n'est pas un but.",
  ["〜ように / 〜ために", "かつ (potentiel)", "がんばる"])

R(130, ["v4-65"], DEUX,
  "{兄|あに}はチームのみんな＿キャプテンに＿。",
  [["に", "えらばれました"],
   ["に", "えらびました"],
   ["を", "えらばれました"],
   ["が", "えらばれました"]],
  "Mon grand frère a été choisi comme capitaine par toute l'équipe.",
  "Celui qui subit l'action est le sujet ({兄|あに}は) et celui qui agit prend **に** : **passif** えらばれました. "
  "Avec に + forme active (えらびました), la phrase ne tient pas.",
  ["passif", "えらぶ"])

R(131, ["v4-65"], DEUX,
  "{父|ちち}が{試合|しあい}を＿に{来|き}て＿。",
  [["おうえんし", "くれました"],
   ["おうえんし", "あげました"],
   ["おうえんして", "くれました"],
   ["おうえん", "もらいました"]],
  "Mon père est venu m'encourager au match.",
  "But d'un déplacement : **radical + に{来|く}る** → おうえんしに{来|く}る. "
  "Mon père fait cela **pour moi** et il est sujet : **〜てくれる**. 〜てあげる irait dans l'autre sens.",
  ["radical + に{来|く}る", "〜てくれる", "おうえんする"])

R(132, ["v4-65"], DEUX,
  "{日本|にほん}では、スポーツ＿{中|なか}でやきゅうがいちばん{人気|にんき}＿あります。",
  [["の", "が"],
   ["が", "が"],
   ["の", "を"],
   ["の", "に"]],
  "Au Japon, parmi les sports, c'est le baseball qui est le plus populaire.",
  "**〜の{中|なか}で** = parmi. **{人気|にんき}がある** = être populaire (comme きょうみがある).",
  ["〜の{中|なか}でいちばん", "{人気|にんき}がある"])

R(133, ["v4-65", "v4-46"], UN,
  "{毎日|まいにち}プールに{通|かよ}って、やっと{百|ひゃく}メートル＿ようになりました。",
  ["{泳|およ}げる", "{泳|およ}げた", "{泳|およ}いで"],
  "Je suis allé à la piscine tous les jours, et j'ai enfin réussi à nager cent mètres.",
  "Une capacité nouvelle : **potentiel + ようになる** → {泳|およ}げるようになりました. "
  "Pas de passé ni de forme en て devant ように.",
  ["potentiel + ようになる", "やっと", "{通|かよ}う"])


# ---------------------------------------------------------------- bloc 14 (leçons 66 à 70)
R(134, ["v4-66", "v4-60"], UN,
  "エアコンのスイッチが＿いるのに、{部屋|へや}がちっともすずしくなりません。",
  ["{入|はい}って", "{入|い}れて", "{入|はい}りて"],
  "La clim est allumée, et pourtant la pièce ne se rafraîchit pas du tout.",
  "**スイッチが** : intransitif **{入|はい}る** + 〜ている (état : c'est allumé). {入|い}れる (allumer) demande を. "
  "{入|はい}る est du groupe 1 : {入|はい}**って**. **〜のに** = pourtant ; **ちっとも + négatif** = pas du tout.",
  ["{入|はい}る / {入|い}れる", "〜のに", "ちっとも〜ない"])

R(135, ["v4-66"], DEUX,
  "{分|わ}からないことばは、インターネット＿しらべ＿ください。",
  [["で", "てみて"],
   ["に", "てみて"],
   ["を", "てみて"]],
  "Les mots que tu ne comprends pas, essaie de les chercher sur Internet.",
  "L'outil ou le moyen : **で** (インターネットで). を marque déjà ことば, に n'indique pas le moyen. "
  "**〜てみる** = essayer de faire.",
  ["で (moyen)", "しらべる", "〜てみる"])

R(136, ["v4-66"], DEUX,
  "この{電子|でんし}レンジの{使|つか}い＿が{分|わ}からないので、＿もらえませんか。",
  [["{方|かた}", "{教|おし}えて"],
   ["{方|かた}", "{習|なら}って"],
   ["もの", "{教|おし}えて"]],
  "Je ne sais pas comment utiliser ce micro-ondes : tu pourrais me l'expliquer ?",
  "**radical + {方|かた}** = la manière de : {使|つか}い{方|かた}. "
  "Je demande à l'autre de m'apprendre : **〜て + もらえませんか** avec {教|おし}える (enseigner). {習|なら}う (apprendre soi-même) irait dans l'autre sens.",
  ["〜{方|かた}", "〜てもらえませんか", "{教|おし}える / {習|なら}う"])

R(137, ["v4-66"], UN,
  "このドアは{前|まえ}に{立|た}つ＿、{自動|じどう}で{開|あ}きます。",
  ["と", "のに", "まで"],
  "Cette porte s'ouvre automatiquement quand on se met devant.",
  "Conséquence **automatique** (à chaque fois) : **forme du dictionnaire + と**. のに (pourtant) et まで (jusqu'à) ne vont pas. "
  "**ドアが{開|あ}く** est intransitif : elle s'ouvre toute seule.",
  ["〜と (conséquence)", "{自動|じどう}", "{開|あ}く"])

R(138, ["v4-66", "v4-80"], UN,
  "{授業|じゅぎょう}{中|ちゅう}は、けいたいを＿ください。",
  ["{使|つか}わないで", "{使|つか}わなくて", "{使|つか}っても"],
  "Pendant le cours, n'utilisez pas votre portable, s'il vous plaît.",
  "Demander de **ne pas** faire : **〜ないでください**. 〜なくてください et 〜てもください n'existent pas. "
  "**〜{中|ちゅう}** = pendant (le cours en cours).",
  ["〜ないでください", "〜{中|ちゅう}", "けいたい"])

R(139, ["v4-67"], UN,
  "その{試合|しあい}は、{明日|あした}の{夜|よる}テレビで＿そうです。",
  ["ほうそうされる", "ほうそうさせる", "ほうそうされた"],
  "Il paraît que ce match sera diffusé demain soir à la télé.",
  "Le match **est diffusé** (on ne dit pas qui diffuse) : **passif** ほうそうされる. ほうそうさせる (faire diffuser) n'a pas de sens. "
  "**{明日|あした}** demande une forme non passée devant そうです.",
  ["passif", "〜そうだ (rumeur)", "ほうそうする"])

R(140, ["v4-67"], UN,
  "きのう、{駅|えき}の{近|ちか}くで{大|おお}きい＿がありました。けがをした{人|ひと}もいるそうです。",
  ["じけん", "わだい", "こうこく", "じょうほう"],
  "Hier, il y a eu un grave incident près de la gare. Il paraît qu'il y a aussi des blessés.",
  "Un événement grave avec des blessés : **じけん**. わだい (sujet de conversation), こうこく (publicité) "
  "et じょうほう (information) ne « se produisent » pas avec des blessés.",
  ["じけん", "〜があった", "〜そうだ"])

R(141, ["v4-67", "v4-75"], UN,
  "{来週|らいしゅう}の{会議|かいぎ}で、{私|わたし}が{研究|けんきゅう}のけっかを＿ことになりました。",
  ["はっぴょうする", "はっぴょうした", "はっぴょうして"],
  "Il a été décidé que je présenterais les résultats de la recherche à la réunion de la semaine prochaine.",
  "**〜ことになる** (c'est décidé, pas par moi) se met après la forme **du dictionnaire** : はっぴょうする.",
  ["〜ことになる", "はっぴょうする", "けっか"])

R(142, ["v4-67", "v4-41"], UN,
  "{駅|えき}で{有名人|ゆうめいじん}＿{会|あ}って、びっくりしました。",
  ["に", "を", "へ"],
  "J'ai croisé une célébrité à la gare, j'ai été surpris.",
  "Rencontrer quelqu'un : **〜に{会|あ}う** (jamais を). へ indique une direction. "
  "**〜て** donne ici la cause de la surprise.",
  ["〜に{会|あ}う", "びっくりする", "forme en て (cause)"])

R(143, ["v4-67"], DEUX,
  "テレビの＿を{見|み}て、このシャンプーを{買|か}って＿。",
  [["こうこく", "みました"],
   ["こうこく", "ありました"],
   ["きしゃ", "みました"]],
  "J'ai vu la pub à la télé, alors j'ai essayé d'acheter ce shampoing.",
  "Ce qui donne envie d'acheter à la télé : **こうこく** (publicité) ; きしゃ est un journaliste. "
  "**〜てみる** = essayer. 〜てあります demande が et un objet, pas une action de moi.",
  ["こうこく", "〜てみる"])

R(144, ["v4-68"], DEUX,
  "{子|こ}どもたち＿、せんそうの＿{世界|せかい}を{作|つく}りたいです。",
  [["のために", "ない"],
   ["のために", "なくて"],
   ["のために", "ありません"]],
  "Pour les enfants, je veux construire un monde sans guerre.",
  "**nom + のために** = pour (au profit de). Devant un nom, la forme **simple** : せんそうの**ない**{世界|せかい} "
  "(dans une proposition relative, が devient souvent の). Ni なくて ni ありません ne se mettent devant un nom.",
  ["〜のために", "relative (の = が)", "せんそう / へいわ"])

R(145, ["v4-68", "v4-49"], UN,
  "この{国|くに}の{人口|じんこう}は、{毎年|まいとし}{少|すこ}しずつ＿います。",
  ["へって", "へらして", "へりって"],
  "La population de ce pays diminue un peu chaque année.",
  "**{人口|じんこう}は** : la population diminue d'elle-même → intransitif **へる** + 〜ている (un changement en cours). "
  "へらす (réduire quelque chose) demande を. へる est du groupe 1 : へ**って**.",
  ["へる / へらす", "〜ずつ", "〜ている"])

R(146, ["v4-68", "v4-74"], DEUX,
  "{会議|かいぎ}で、{日本|にほん}のけいざい＿、みんなの＿を{聞|き}きました。",
  [["について", "{意見|いけん}"],
   ["にとって", "{意見|いけん}"],
   ["について", "ゆめ"]],
  "À la réunion, nous avons écouté l'avis de chacun sur l'économie japonaise.",
  "Le sujet : **〜について** ; 〜にとって = du point de vue de. Ce qu'on demande en réunion : **{意見|いけん}** (avis), pas ゆめ (rêve).",
  ["〜について", "{意見|いけん}", "けいざい"])

R(147, ["v4-68", "v4-46"], UN,
  "ぎじゅつが＿、せいかつがとても{便利|べんり}になりました。",
  ["{進|すす}んで", "{進|すす}めて", "{進|すす}んだのに"],
  "La technique a progressé, et la vie est devenue très pratique.",
  "**ぎじゅつが** : la technique avance d'elle-même → intransitif **{進|すす}む** ; {進|すす}める demande を. "
  "La forme en て donne la cause ; のに (pourtant) contredit le résultat positif.",
  ["{進|すす}む / {進|すす}める", "forme en て (cause)", "〜になる"])

R(148, ["v4-68", "v4-76", "v4-49"], DEUX,
  "{日本|にほん}の＿にも、{大分|だいぶ}なれて＿。",
  [["せいかつ", "きました"],
   ["せいかつ", "みました"],
   ["ぼうえき", "きました"]],
  "Je me suis pas mal habitué à la vie au Japon.",
  "S'habituer **à la vie quotidienne** : せいかつになれる ; ぼうえき (commerce extérieur) n'a pas de sens ici. "
  "**〜てくる** : un changement qui s'est fait peu à peu jusqu'à maintenant. 〜てみる (essayer) ne va pas avec なれる.",
  ["〜になれる", "〜てくる", "{大分|だいぶ}"])

R(149, ["v4-69", "v4-46"], UN,
  "{引|ひ}っこしたので、{近所|きんじょ}の{人|ひと}に＿に{行|い}きました。",
  ["あいさつ", "おみまい", "{見物|けんぶつ}"],
  "Comme j'ai emménagé, je suis allé me présenter aux voisins.",
  "Au Japon, après un déménagement, on va **saluer** les voisins : **あいさつに{行|い}く**. "
  "おみまい, c'est pour un malade ; {見物|けんぶつ}, pour un lieu touristique. **nom + に{行|い}く** = aller pour.",
  ["{近所|きんじょ}", "nom + に{行|い}く", "あいさつ"])

R(150, ["v4-69", "v4-80"], DEUX,
  "{駅|えき}を{出|で}たら、{道|みち}の{右|みぎ}＿を{歩|ある}いて、{二|ふた}つ{目|め}のかど＿まがってください。",
  [["がわ", "を"],
   ["へん", "を"],
   ["がわ", "が"]],
  "En sortant de la gare, marchez sur le côté droit de la rue, puis tournez au deuxième coin.",
  "Le côté d'une rue : **{右|みぎ}がわ**. へん veut dire « les environs ». "
  "Tourner à un coin : **かどをまがる** (を = l'endroit qu'on passe). が ferait du coin le sujet.",
  ["〜がわ", "かどをまがる", "〜{目|め}"])

R(151, ["v4-69", "v4-80"], UN,
  "このさかはとても{急|きゅう}で、{歩|ある}き＿です。",
  ["にくい", "やすい", "すぎ"],
  "Cette côte est très raide, c'est difficile d'y marcher.",
  "Une pente raide → **difficile** à … : radical + **にくい**. 〜やすい (facile) contredit la pente. "
  "{歩|ある}きすぎです (on marche trop) ne décrit pas la côte.",
  ["〜にくい / 〜やすい", "さか"])

R(152, ["v4-69"], DEUX,
  "コンサートの{会場|かいじょう}＿、{車|くるま}で{来|こ}ない＿ください。",
  [["には", "で"],
   ["では", "で"],
   ["には", "ても"]],
  "Ne venez pas en voiture au lieu du concert, s'il vous plaît.",
  "Destination de {来|く}る : **に** (+ は pour le thème) ; では marque le lieu d'une action. "
  "Demander de ne pas faire : **〜ないでください**.",
  ["〜には (destination)", "〜ないでください", "{会場|かいじょう}"])

R(153, ["v4-69", "v4-63"], DEUX,
  "いなかの＿が、{都市|とし}＿{空気|くうき}がきれいです。",
  [["ほう", "より"],
   ["ほう", "ほど"],
   ["ほど", "より"]],
  "À la campagne, l'air est plus pur qu'en ville.",
  "Comparaison : **AのほうがBより〜** (A est plus … que B). ほど ne s'emploie qu'avec un négatif.",
  ["〜のほうが〜より", "いなか / {都市|とし}", "{空気|くうき}"])

R(154, ["v4-70"], UN,
  "このジェットコースターは、{百二十|ひゃくにじゅう}センチ＿でなければ{乗|の}れません。",
  ["{以上|いじょう}", "{以下|いか}", "まで"],
  "Pour monter dans ces montagnes russes, il faut mesurer au moins 1,20 m.",
  "**〜でなければ〜ない** = il faut être … pour. Une taille minimale : **{以上|いじょう}** (… et plus). "
  "{以下|いか} voudrait dire « 1,20 m ou moins » : les grands ne pourraient pas monter.",
  ["{以上|いじょう} / {以下|いか}", "〜なければ〜ない", "potentiel"])

R(155, ["v4-70", "v4-50"], UN,
  "{前|まえ}から{三|さん}＿のせきにすわってください。",
  ["ばんめ", "ばい", "ずつ"],
  "Asseyez-vous à la troisième place en partant de l'avant.",
  "Un rang : **〜ばんめ** ({三|さん}ばんめ = le troisième). 〜ばい (fois plus) et 〜ずつ (chacun) ne donnent pas une place.",
  ["〜ばんめ", "せき", "〜から"])

R(156, ["v4-70"], UN,
  "このにもつの＿は{何|なん}キロですか。",
  ["{重|おも}さ", "{長|なが}さ", "{高|たか}さ", "{大|おお}きさ"],
  "Combien pèse ce bagage (en kilos) ?",
  "Des kilos mesurent un **poids** : **{重|おも}さ** (adjectif en い → さ = nom). "
  "{長|なが}さ (longueur), {高|たか}さ (hauteur) et {大|おお}きさ (taille) ne se comptent pas en kilos.",
  ["adjectif + さ", "キロ"])

R(157, ["v4-70", "v4-49"], DEUX,
  "{一人|ひとり}{五百円|ごひゃくえん}＿{六人|ろくにん}で、{合計|ごうけい}＿{円|えん}です。",
  [["ずつ", "{三千|さんぜん}"],
   ["ずつ", "{三百|さんびゃく}"],
   ["ずつ", "{千|せん}"]],
  "Cinq cents yens par personne, pour six personnes : trois mille yens au total.",
  "**〜ずつ** = … chacun. 500 × 6 = **{三千|さんぜん}{円|えん}** : c'est le **{合計|ごうけい}** (total).",
  ["〜ずつ", "{合計|ごうけい}"])

R(158, ["v4-70", "v4-75", "v4-68"], UN,
  "{去年|きょねん}と＿と、{今年|ことし}は{人口|じんこう}が{十|じゅっ}パーセントふえました。",
  ["くらべる", "くらべて", "くらべた"],
  "Par rapport à l'an dernier, la population a augmenté de dix pour cent cette année.",
  "Expression fixe : **〜とくらべると** (si on compare avec …) : forme du dictionnaire + と. "
  "くらべてと et くらべたと n'existent pas.",
  ["〜とくらべると", "パーセント", "ふえる"])


# ---------------------------------------------------------------- bloc 15 (leçons 71 à 75)
PROF = "Tu parles à ton professeur. Complète la phrase."

R(159, ["v4-71"], PROF,
  "{先生|せんせい}、ケーキを{作|つく}りました。どうぞ＿ください。",
  ["めしあがって", "いただいて", "めしあがり"],
  "Professeur, j'ai fait un gâteau. Servez-vous, je vous en prie.",
  "Le professeur mange : verbe de **respect めしあがる** + 〜てください. "
  "いただく est la modestie (c'est moi qui mange). めしあがりください sans お n'existe pas (on dit おめしあがりください).",
  ["めしあがる / いただく", "〜てください"])

R(160, ["v4-71", "v4-72"], UN,
  "{先生|せんせい}が＿とおり、{試験|しけん}はとてもむずかしかったです。",
  ["おっしゃった", "もうした", "もうしあげた"],
  "Comme le professeur l'avait dit, l'examen était très difficile.",
  "Le professeur parle : **respect おっしゃる**. もうす et もうしあげる sont la modestie, pour mes propres paroles. "
  "**〜たとおり** = comme (on l'avait dit).",
  ["おっしゃる / もうす", "〜たとおり"])

R(161, ["v4-71"], PROF,
  "{田中|たなか}さんの{新|あたら}しい{住所|じゅうしょ}を＿ですか。",
  ["ごぞんじ", "ぞんじ", "おぞんじ"],
  "Connaissez-vous la nouvelle adresse de M. Tanaka ?",
  "Demander si une personne respectée sait quelque chose : **ごぞんじですか** (respect de {知|し}っている). "
  "ぞんじる est la modestie (pour soi), et le préfixe est ご, pas お.",
  ["ごぞんじ / ぞんじる", "〜ですか"])

R(162, ["v4-71", "v4-72"], PROF,
  "{休|やす}みの{日|ひ}は、よく{何|なに}を＿か。",
  ["なさいます", "いたします", "なさります", "いたされます"],
  "Que faites-vous souvent pendant vos jours de congé ?",
  "Ce que **fait** le professeur : respect **なさる**, avec la forme en ます irrégulière **なさいます** (pas なさります). "
  "いたす est la modestie, pour moi. いたされる n'existe pas.",
  ["なさる / いたす", "forme en ます de なさる"])

R(163, ["v4-71"], PROF,
  "{先生|せんせい}、{昨日|きのう}はよく＿か。",
  ["お{休|やす}みになりました", "お{休|やす}みしました", "お{休|やす}みいたしました"],
  "Professeur, avez-vous bien dormi hier soir ?",
  "Respect : **お + radical + になる** → お{休|やす}みになる. "
  "お〜する et お〜いたす sont la modestie : pour ce que **je** fais pour quelqu'un.",
  ["お〜になる (respect)", "お〜する (modestie)"])

R(164, ["v4-72", "v4-71"], "Tu te présentes à un client. Complète la phrase.",
  "はじめまして。{田中|たなか}と＿。どうぞよろしくおねがいいたします。",
  ["もうします", "おっしゃいます", "ございます"],
  "Enchanté. Je m'appelle Tanaka. Ravi de faire votre connaissance.",
  "Dire son propre nom : modestie **〜ともうします**. おっしゃる est le respect (pour le nom des autres). "
  "ございます remplace ある / です, pas « s'appeler ».",
  ["もうす / おっしゃる", "〜と (citation)"])

R(165, ["v4-73"], "Tu arrives en retard à un rendez-vous. Complète la phrase.",
  "＿。{電車|でんしゃ}がおくれてしまって…。",
  ["おまたせしました", "おかえりなさい", "おかげさまで", "おつかれさまでした"],
  "Désolé de t'avoir fait attendre. Le train a eu du retard…",
  "En arrivant après l'autre : **おまたせしました**. おかえりなさい accueille quelqu'un qui rentre, "
  "おかげさまで répond à « comment ça va », おつかれさまでした remercie pour un travail. **〜てしまって** donne l'excuse.",
  ["おまたせしました", "〜てしまう (excuse)"])

R(166, ["v4-73", "v4-52"], UN,
  "A：{試験|しけん}、どうでしたか。　B：＿、ごうかくできました。",
  ["おかげさまで", "おめでとうございます", "どういたしまして", "おまたせしました"],
  "A : Alors, cet examen ? B : Grâce à vous, j'ai réussi.",
  "Annoncer une bonne nouvelle à quelqu'un qui s'en inquiétait : **おかげさまで** (grâce à vous). "
  "おめでとう, c'est A qui le dira ; どういたしまして répond à un merci ; おまたせしました, à une attente.",
  ["おかげさまで", "ごうかくできる (potentiel)"])

R(167, ["v4-73"], "Au bureau, A part avant ses collègues. Complète la phrase.",
  "A：では、＿。　B：おつかれさまでした。",
  ["おさきにしつれいします", "いってらっしゃい", "おじゃまします", "おかえりなさい"],
  "A : Bon, je m'en vais avant vous. B : Merci pour ton travail.",
  "Partir du bureau avant les autres : **おさきにしつれいします** ; on lui répond おつかれさまでした. "
  "いってらっしゃい se dit à celui qui part (pas par lui), おじゃまします en entrant chez quelqu'un, おかえりなさい à celui qui rentre.",
  ["おさきにしつれいします", "おつかれさまでした"])

R(168, ["v4-73", "v4-51"], UN,
  "{部長|ぶちょう}：{明日|あした}までにしりょうを{作|つく}っておいてください。　{私|わたし}：はい、＿。",
  ["しょうちしました", "どういたしまして", "おせわになりました", "ようこそ"],
  "Le chef : Prépare les documents pour demain, s'il te plaît. Moi : Oui, entendu.",
  "Accepter une consigne d'un supérieur : **しょうちしました** (entendu). "
  "どういたしまして répond à un merci, おせわになりました remercie pour une longue aide, ようこそ accueille.",
  ["しょうちしました", "〜ておく", "〜までに"])

R(169, ["v4-73", "v4-72"], UN,
  "{一年間|いちねんかん}、いろいろ{教|おし}えて＿、ほんとうにおせわになりました。",
  ["いただいて", "さしあげて", "いたして"],
  "Merci de m'avoir appris tant de choses pendant cette année, vous m'avez beaucoup aidé.",
  "Recevoir un service d'une personne respectée : **〜ていただく** (modestie de 〜てもらう). "
  "〜てさしあげる, c'est moi qui rends service ; いたす (faire) ne se met pas après une forme en て.",
  ["〜ていただく", "おせわになりました"])

R(170, ["v4-74"], DEUX,
  "{会社|かいしゃ}をやめた＿は、{家|いえ}から{遠|とお}かった＿です。",
  [["りゆう", "から"],
   ["りゆう", "ので"],
   ["けっか", "から"]],
  "J'ai quitté l'entreprise parce qu'elle était loin de chez moi.",
  "**〜りゆうは〜からです** = la raison, c'est que…. ので ne se met pas devant です. "
  "けっか (résultat) ne répond pas à « pourquoi ».",
  ["りゆう", "〜からです / 〜ので"])

R(171, ["v4-74", "v4-59"], DEUX,
  "この{試験|しけん}をもうしこむ＿は、{写真|しゃしん}が＿です。",
  [["のに", "ひつよう"],
   ["ので", "ひつよう"],
   ["のに", "じゆう"]],
  "Pour s'inscrire à cet examen, il faut une photo.",
  "**verbe + のに + ひつよう** = il faut … pour (ce qui est nécessaire à une action). "
  "ので (parce que) n'exprime pas ce but. じゆう (libre) ne va pas avec 写真が.",
  ["〜のに (but) + ひつよう", "もうしこむ"])

R(172, ["v4-74", "v4-54"], UN,
  "{私|わたし}はその{計画|けいかく}＿はんたいです。お{金|かね}がかかりすぎますから。",
  ["に", "を", "が"],
  "Je suis contre ce projet : il coûte trop cher.",
  "**〜にはんたいだ / 〜にさんせいだ** = être contre / pour …, toujours avec **に**. "
  "**〜すぎる** : trop.",
  ["〜にはんたい / さんせい", "〜すぎる"])

R(173, ["v4-74"], UN,
  "{今日|きょう}は＿な{日|ひ}なので、いつもより{高|たか}いレストランへ{行|い}きます。",
  ["{特別|とくべつ}", "ふつう", "ひつよう"],
  "Aujourd'hui est un jour spécial, alors on va dans un restaurant plus cher que d'habitude.",
  "Une raison d'aller dans un restaurant **plus cher que d'habitude** : un jour **{特別|とくべつ}**. "
  "ふつうな{日|ひ} (un jour normal) contredit いつもより ; ひつようなひ ne veut rien dire ici.",
  ["{特別|とくべつ} / ふつう", "adjectif en な + nom", "いつもより"])

R(174, ["v4-74"], UN,
  "わかいうちに、いろいろな＿をしたいです。",
  ["けいけん", "しゅうかん", "きそく", "りゆう"],
  "Tant que je suis jeune, je veux vivre toutes sortes d'expériences.",
  "Vivre des choses : **けいけんをする**. しゅうかん (habitude), きそく (règlement) et りゆう (raison) ne se « font » pas. "
  "**〜うちに** = tant que, pendant que (c'est encore possible).",
  ["けいけん", "〜うちに", "〜たい"])

R(175, ["v4-75"], UN,
  "{名前|なまえ}を＿ないように、もう{一度|いちど}{見|み}てください。",
  ["まちがえ", "まちがい", "まちがえて"],
  "Vérifiez encore une fois pour ne pas vous tromper de nom.",
  "**まちがえる** est un verbe (groupe 2) : forme en ない → まちがえ**ない**. まちがい est le **nom** (une erreur). "
  "**〜ないように** = pour ne pas.",
  ["まちがえる / まちがい", "〜ないように"])

R(176, ["v4-75"], UN,
  "{父|ちち}が{行|い}けなかったので、{父|ちち}の＿に{母|はは}が{学校|がっこう}へ{行|い}きました。",
  ["かわり", "かたち", "けっか"],
  "Mon père n'a pas pu y aller, alors c'est ma mère qui est allée à l'école à sa place.",
  "**〜のかわりに** = à la place de. かたち (forme) et けっか (résultat) ne disent pas un remplacement.",
  ["〜のかわりに", "potentiel négatif"])

R(177, ["v4-75", "v4-63"], UN,
  "{火事|かじ}の＿は、エレベーターを{使|つか}わないでください。",
  ["{場合|ばあい}", "わけ", "ようす"],
  "En cas d'incendie, n'utilisez pas l'ascenseur.",
  "**〜の{場合|ばあい}は** = en cas de (consignes, règlements). わけ (raison) et ようす (air, état) ne forment pas une condition.",
  ["〜{場合|ばあい}は", "〜ないでください"])

R(178, ["v4-75", "v4-78"], DEUX,
  "{田中|たなか}さんは{朝|あさ}から＿がおかしいです。{何|なに}かあった＿ですね。",
  [["ようす", "よう"],
   ["かたち", "よう"],
   ["ようす", "ように"]],
  "M. Tanaka a un drôle d'air depuis ce matin. On dirait qu'il s'est passé quelque chose.",
  "L'air, l'attitude de quelqu'un : **ようす**. Supposer d'après ce qu'on observe : **〜ようです** (on dirait que). "
  "ようにです n'existe pas ; かたち (forme) ne décrit pas une personne.",
  ["ようす", "〜ようだ (supposition)", "おかしい"])

R(179, ["v4-75"], UN,
  "{昨日|きのう}{学校|がっこう}を{休|やす}んだ＿を{話|はな}してください。",
  ["わけ", "ため", "{場合|ばあい}"],
  "Explique-moi pourquoi tu as manqué l'école hier.",
  "La raison, l'explication de quelque chose : **わけ** (〜わけを{話|はな}す). "
  "ため ne s'emploie pas seul comme complément, {場合|ばあい} (cas) ne donne pas une raison.",
  ["わけ", "proposition relative", "〜てください"])


# ---------------------------------------------------------------- bloc 16 (leçons 76 à 80)
R(180, ["v4-76"], UN,
  "{今|いま}、なくしたかさを＿いるところです。",
  ["さがして", "しらべて", "さがす"],
  "Je suis justement en train de chercher le parapluie que j'ai perdu.",
  "Chercher un **objet** perdu : **さがす** ; しらべる, c'est chercher une information. "
  "**〜ているところ** = être en train de (forme en て + いるところ).",
  ["さがす / しらべる", "〜ているところ"])

R(181, ["v4-76"], DEUX,
  "この{歌|うた}を{聞|き}く＿、{国|くに}の{家族|かぞく}を＿。",
  [["と", "{思|おも}い{出|だ}します"],
   ["と", "おぼえます"],
   ["のに", "{思|おも}い{出|だ}します"]],
  "Quand j'écoute cette chanson, je pense à ma famille restée au pays.",
  "Ce qui arrive **à chaque fois** : **〜と** (forme du dictionnaire + と). のに (pourtant) n'a pas de sens. "
  "Se rappeler, penser à : **{思|おも}い{出|だ}す** ; おぼえる veut dire apprendre par cœur.",
  ["〜と (à chaque fois)", "{思|おも}い{出|だ}す / おぼえる"])

R(182, ["v4-76"], DEUX,
  "{新|あたら}しい{仕事|しごと}＿なれる＿、{三|さん}か{月|げつ}かかりました。",
  [["に", "まで"],
   ["を", "まで"],
   ["に", "までに"],
   ["に", "から"]],
  "Il m'a fallu trois mois pour m'habituer à mon nouveau travail.",
  "**〜になれる** = s'habituer à. Le temps qu'il faut **jusqu'à** ce que ça arrive : **〜まで** + かかる. "
  "までに marque une date limite, から un point de départ.",
  ["〜になれる", "〜まで + かかる"])

R(183, ["v4-76"], UN,
  "このアパートでは、{犬|いぬ}やねこを＿もいいですか。",
  ["かって", "{買|か}って", "うえて"],
  "Dans cet appartement, on a le droit d'avoir un chien ou un chat ?",
  "Avoir un animal chez soi : **かう** (avoir un animal), même son que {買|か}う (acheter) : on ne demande pas la permission d'acheter un chien **dans** l'appartement. "
  "うえる = planter. **〜てもいいですか** = demander la permission.",
  ["かう (animal) / {買|か}う", "〜てもいいですか"])

R(184, ["v4-76"], DEUX,
  "このくつが{足|あし}に＿かどうか、はいて＿もいいですか。",
  [["{合|あ}う", "みて"],
   ["{会|あ}う", "みて"],
   ["{合|あ}う", "おいて"]],
  "Je peux essayer ces chaussures pour voir si elles me vont ?",
  "Aller bien, être à la bonne taille : **〜に{合|あ}う** ; {会|あ}う = rencontrer quelqu'un. **〜かどうか** = si … ou non. "
  "**〜てみる** = essayer ; 〜ておく (à l'avance) ne va pas.",
  ["{合|あ}う / {会|あ}う", "〜かどうか", "〜てみる"])

R(185, ["v4-77"], UN,
  "{宿題|しゅくだい}をわすれて、{先生|せんせい}に＿。",
  ["しかられました", "しかりました", "ほめられました"],
  "J'ai oublié mes devoirs, et le professeur m'a grondé.",
  "Le professeur gronde, moi je subis : **passif** (〜に + しかられる). しかりました dirait que c'est moi qui gronde. "
  "On n'est pas félicité (ほめられる) pour un oubli.",
  ["passif", "しかる / ほめる"])

R(186, ["v4-77"], UN,
  "{明日|あした}、{子|こ}どもを{病院|びょういん}へ＿{行|い}きます。",
  ["つれて", "{持|も}って", "つれって"],
  "Demain, j'emmène mon enfant à l'hôpital.",
  "Emmener **une personne** : **つれて{行|い}く** ; {持|も}って{行|い}く, c'est pour un objet. "
  "つれる est du groupe 2 : つれ**て**.",
  ["つれて{行|い}く / {持|も}って{行|い}く", "forme en て (groupe 2)"])

R(187, ["v4-77"], UN,
  "{分|わ}からないことがあったら、えんりょ＿{聞|き}いてください。",
  ["しないで", "しなくて", "して"],
  "S'il y a quelque chose que tu ne comprends pas, n'hésite pas à demander.",
  "**えんりょしないで** = sans te gêner (〜ないで + action). えんりょしなくて ne se combine pas avec une demande, "
  "et えんりょして (en te retenant) dit le contraire. **〜たら** = s'il y a…",
  ["えんりょしないで", "〜ないで + action", "〜たら"])

R(188, ["v4-77"], UN,
  "かさを{電車|でんしゃ}にわすれた＿に{気|き}がついたのは、{家|いえ}に{着|つ}いてからでした。",
  ["こと", "もの", "ところ"],
  "Je ne me suis rendu compte que j'avais oublié mon parapluie dans le train qu'une fois arrivé chez moi.",
  "**〜ことに{気|き}がつく** = se rendre compte **que** … (こと transforme la phrase en nom). "
  "もの (objet) et ところ (endroit) ne reprennent pas un fait. **〜てから** = après.",
  ["〜ことに{気|き}がつく", "〜てから", "〜のは〜だ"])

R(189, ["v4-77", "v4-55"], UN,
  "このじしょは、{日本語|にほんご}の{勉強|べんきょう}にきっと＿と{思|おも}いますよ。",
  ["やくに{立|た}つ", "やくを{立|た}つ", "やくに{立|た}ちて"],
  "Je pense que ce dictionnaire te sera sûrement utile pour étudier le japonais.",
  "Expression fixe : **〜にやくに{立|た}つ** (être utile pour). **きっと〜と{思|おも}う** : forme simple devant と. "
  "{立|た}つ est du groupe 1 : {立|た}ちて n'existe pas.",
  ["やくに{立|た}つ", "きっと〜と{思|おも}う"])

R(190, ["v4-77"], UN,
  "{雨|あめ}に＿ないように、かさを{持|も}って{行|い}きなさい。",
  ["ぬれ", "ぬら", "ぬれて"],
  "Prends un parapluie pour ne pas te faire mouiller par la pluie.",
  "**ぬれる** (se mouiller) est du groupe 2 : forme en ない → ぬれない. **〜ないように** = pour ne pas.",
  ["ぬれる", "〜ないように", "〜なさい"])

R(191, ["v4-78"], UN,
  "かぜをひいているんですから、＿をしないで{休|やす}んでください。",
  ["むり", "{不便|ふべん}", "きけん"],
  "Tu as un rhume, alors ne force pas et repose-toi.",
  "**むりをする** = forcer, en faire trop : むりをしないで = ne force pas. "
  "{不便|ふべん} (pas pratique) et きけん (danger) ne se construisent pas avec をする. **〜んですから** donne la raison.",
  ["むりをする", "〜ないで", "〜んですから"])

R(192, ["v4-78"], UN,
  "{田中|たなか}さんが{会議|かいぎ}におくれるのは＿ですね。いつも{早|はや}く{来|く}るのに。",
  ["めずらしい", "すばらしい", "ねむい"],
  "C'est rare que M. Tanaka soit en retard à une réunion. D'habitude il arrive tôt.",
  "Ce qui n'arrive presque jamais : **めずらしい**. Être en retard n'est pas すばらしい (formidable), et ねむい (avoir sommeil) ne qualifie pas un fait. "
  "**〜のに** en fin de phrase : « alors que d'habitude… ».",
  ["めずらしい", "〜のは", "〜のに"])

R(193, ["v4-78"], UN,
  "{昨日|きのう}おそくまで{起|お}きていたので、{授業|じゅぎょう}{中|ちゅう}ずっとねむ＿。",
  ["かったです", "いでした", "りました"],
  "J'étais resté debout tard hier, alors j'ai eu sommeil pendant tout le cours.",
  "**ねむい** est un adjectif en い : passé poli ねむ**かったです** (jamais 〜いでした). "
  "ねむりました vient du verbe ねむる (dormir) : on ne dort pas « en cours » si on a sommeil.",
  ["ねむい / ねむる", "passé des adjectifs en い", "〜{中|ちゅう}"])

R(194, ["v4-79"], UN,
  "{日本語|にほんご}は、{田中|たなか}{先生|せんせい}＿おそわりました。",
  ["に", "を", "が"],
  "J'ai appris le japonais avec le professeur Tanaka.",
  "Apprendre **de** quelqu'un : **〜におそわる** (comme 〜に{習|なら}う). を marque déjà la matière ({日本語|にほんご}), "
  "et le professeur n'est pas le sujet : c'est lui qui enseigne ({教|おし}える).",
  ["〜におそわる / {教|おし}える", "particules に / を"])

R(195, ["v4-79"], UN,
  "{仕事|しごと}が＿ら、{飲|の}みに{行|い}きませんか。",
  ["すんだ", "{住|す}んだ", "すむ"],
  "Quand tu auras fini le travail, ça te dit d'aller boire un verre ?",
  "Le travail **se termine** : **すむ** (se terminer), même son que {住|す}む (habiter). "
  "**〜たら** se forme sur la forme en た : すんだら.",
  ["すむ / {住|す}む", "〜たら", "radical + に{行|い}く"])

R(196, ["v4-79"], UN,
  "{駅|えき}で{友|とも}だちと＿から、{一人|ひとり}で{買|か}い{物|もの}をしました。",
  ["わかれて", "わけて", "わかって"],
  "Après avoir quitté mon ami à la gare, j'ai fait les courses seul.",
  "Se quitter : **〜とわかれる**. わける (partager, séparer quelque chose) demande を ; わかる (comprendre) n'a pas de sens. "
  "**〜てから** = après.",
  ["わかれる / わける", "〜てから"])

R(197, ["v4-79"], UN,
  "{兄|あに}が{駅|えき}まで{車|くるま}に＿くれました。",
  ["{乗|の}せて", "{乗|の}って", "{降|お}ろして"],
  "Mon grand frère m'a emmené en voiture jusqu'à la gare.",
  "Faire monter quelqu'un dans sa voiture : **{乗|の}せる** + 〜てくれる (pour moi). "
  "{乗|の}って くれる dirait que mon frère est monté pour moi. {降|お}ろす (déposer) ne va pas avec 〜まで{車|くるま}に.",
  ["{乗|の}せる / {乗|の}る", "〜てくれる"])

R(198, ["v4-79"], DEUX,
  "かぎは、＿かばんに{入|い}れた＿です。",
  [["たしか", "はず"],
   ["たしか", "ため"],
   ["ぜひ", "はず"]],
  "La clé, si je me souviens bien, je l'ai normalement mise dans mon sac.",
  "**たしか** = si je me souviens bien ; **〜はずだ** = normalement, logiquement. "
  "ため (but, cause) ne finit pas cette phrase ; ぜひ sert aux souhaits.",
  ["たしか", "〜はずだ"])

R(199, ["v4-79", "v4-68"], UN,
  "この{町|まち}は{工業|こうぎょう}が＿で、{大|おお}きい{工場|こうじょう}がたくさんあります。",
  ["さかん", "きけん", "しつれい", "てきとう"],
  "L'industrie est florissante dans cette ville, il y a beaucoup de grandes usines.",
  "Une activité très développée dans un lieu : **さかん**. きけん (dangereux), しつれい (impoli) et てきとう (approprié) "
  "n'expliquent pas qu'il y ait beaucoup d'usines.",
  ["さかん", "adjectif en な + で"])

R(200, ["v4-79", "v4-63"], UN,
  "じしんで{家|いえ}が＿のが{分|わ}かりました。",
  ["ゆれている", "ゆらしている", "ゆれて"],
  "J'ai senti la maison trembler à cause du séisme.",
  "La maison tremble d'elle-même : intransitif **ゆれる** + 〜ている ; ゆらす (secouer quelque chose) demande を. "
  "**〜のが{分|わ}かる** : forme simple + の.",
  ["ゆれる / ゆらす", "〜のが{分|わ}かる", "じしん"])

R(201, ["v4-80"], UN,
  "{二人|ふたり}は{子|こ}どものころから、ずっと{手紙|てがみ}を{送|おく}り＿います。",
  ["{合|あ}って", "すぎて", "やすくて"],
  "Ces deux-là s'écrivent des lettres depuis qu'ils sont enfants.",
  "**radical + {合|あ}う** = l'un à l'autre (réciproque) : {送|おく}り{合|あ}っている. "
  "〜すぎる (trop) et 〜やすい (facile à) ne disent pas l'échange.",
  ["〜{合|あ}う", "〜ている", "ずっと"])


# ---------------------------------------------------------------- contrôles et écriture
def plain(s): return re.sub(r'\{([^|{}]+)\|[^{}]+\}', r'\1', s or '').replace('**', '').replace('==', '')
def stem(jp):
    p = plain(jp).lstrip('〜')
    if p.endswith('する') and len(p) > 2: return p[:-2]
    if len(p) > 1 and p[-1] in 'うくぐすつぬぶむるい': return p[:-1]
    return p

def mots():
    man = json.load(open('data/manifest.json'))
    out = {}
    for f in man['blocks']:
        b = json.load(open(f))
        for l in b['lessons']:
            out[l['id']] = l['words']
    return out

def main(path, complet):
    errs = []
    M = mots()
    ids = set()
    cover = {f"v4-{i}": 0 for i in range(41, 81)}
    for x in QS:
        qid = f"v4-r{x['n']:03d}"
        if qid in ids: errs.append(f"{qid} : id en double")
        ids.add(qid)
        nb = x['jp'].count('＿')
        ch = x['choices']
        if not 2 <= len(ch) <= 4: errs.append(f"{qid} : 2 à 4 choix")
        if not 0 <= x['a'] < len(ch): errs.append(f"{qid} : a hors des choix")
        for c in ch:
            if nb >= 2 and not (isinstance(c, list) and len(c) == nb): errs.append(f"{qid} : chaque choix doit avoir {nb} morceaux")
            if nb < 2 and not isinstance(c, str): errs.append(f"{qid} : choix simple attendu")
        vus = [plain(' / '.join(c) if isinstance(c, list) else c) for c in ch]
        if len(set(vus)) != len(vus): errs.append(f"{qid} : deux choix identiques sans furigana")
        if len(x['notions']) < 2: errs.append(f"{qid} : au moins 2 notions")
        if not x['explain'] or not x['fr']: errs.append(f"{qid} : fr et explain obligatoires")
        texte = plain(x['jp'] + ' ' + ' '.join(' '.join(c) if isinstance(c, list) else c for c in ch))
        for l in x['lecons']:
            if l not in cover: errs.append(f"{qid} : leçon inconnue {l}"); continue
            cover[l] += 1
            if not any(stem(w['jp']) and stem(w['jp']) in texte for w in M[l]):
                errs.append(f"{qid} : aucun mot de {l} dans la question")
    manque = [l for l, n in cover.items() if n < 3]
    if complet and manque: errs.append("moins de 3 questions pour : " + ', '.join(manque))
    if errs:
        print('\n'.join(errs)); sys.exit(1)
    data = {"niveau": "N4", "questions": [
        {"id": f"v4-r{x['n']:03d}", "q": x['q'], "jp": x['jp'], "choices": x['choices'], "a": x['a'],
         "fr": x['fr'], "explain": x['explain'], "notions": x['notions']} for x in QS]}
    # Une question par bloc, une clé par ligne : diffs lisibles.
    lignes = ['{ "niveau": "N4", "questions": [']
    for i, q in enumerate(data['questions']):
        champs = [f'    {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}' for k, v in q.items()]
        lignes.append('  {\n' + ',\n'.join(champs) + '\n  }' + (',' if i < len(data['questions']) - 1 else ''))
    lignes.append('] }')
    open(path, 'w').write('\n'.join(lignes) + '\n')
    json.load(open(path))
    print(f"ok {len(QS)} questions ; leçons à moins de 3 : {len(manque)}")

if __name__ == '__main__':
    main(sys.argv[1], '--complet' in sys.argv)
