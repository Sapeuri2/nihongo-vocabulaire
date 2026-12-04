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
