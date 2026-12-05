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
