
import random


class Chatbot:

    def __init__(self):

        self.responses = {

            "salem": [
                "Wa 3alaykom salem ya ghali ",
                "Ahla bik ! Chnia loumour ?",
                "Ya mar7ba bik sahbi !",
                "Salem w ra7met Allah !",
                "Chnowa a7welek ?"
            ],

            "aslema": [
                "Aslema ya ghali !",
                "Ahla w sahla !",
                "Aslema ! Labes ?",
                "Ya  mar7ba !"
            ],

            "sbe7 el khir": [
                "Sbe7 ennour ya ghali ",
                "Sbe7 el ward w el yasmine !",
                "Sbe7ek mabrouk !"
            ],

            "msa el khir": [
                "Msa ennour !",
                "Msa el ward ya sahbi !",
                "Msaek mabrouk !"
            ],

            "bonne nuit": [
                "Bonne nuit ya ghali, a7lem sa3ida ",
                "Tisba7 3la khir !",
                "Erta7 w nraw7ou ghodwa !"
            ],

            "chbik": [
                "Mabeya chay gn ",
                "Bara lel Gemini tawa y9ollek chbini",
                "Bara lel Cloud tawa y9ollek chbini",
                "Chbik enti ? 3lech tes2el ?"
            ],

            "chnia 7walek": [
                "Heni hamdoulah sahbi !",
                "Ne7mdou Rabbi w nochkrouh.",
                "Hamdoulah, w enti chnowa a7welek ?",
                "Labes, dima hamdoulah !"
            ],

            "labes": [
                "Hamdoulah ",
                "Labes labes, dima hamdoulah !",
                "Labes, enti labes ?"
            ],

            "chesmek": [
                "Ena Chatbot Tounsi, masnou3 bel Python !",
                "Esmi Chatbot, ama tnajem tesamini kif ma t7eb."
            ],

            "chkoun enti": [
                "Ena chatbot masnou3 bel Python w CustomTkinter... ama mizelt ma kamaltch 9rayti ",
                "Ena sa7bek el digital !"
            ],

            "9addech 3omrek": [
                "3omri yet7seb bel lignes de code ",
                "Mazel sghir, ama net3allem kol nhar !"
            ],

            "3lech": [
                "5ater haka 9aletli el programmation ",
                "Ma na3refch, enti chnowa ra2yek ?",
                "Sou2el s3ib chwaya, fasserli !"
            ],

            "kifech": [
                "Chnowa beldhabet t7eb ta3ref ?",
                "Fasserli chwaya bech na3tik ijeba.",
                "Bchwaya bchwaya taw nefhmouha !"
            ],

            "win": [
                "Win t7ebni nkoun ?",
                "Fi monde el code !"
            ],

            "3lech le": [
                "3lech le ? kol chay mumkin",
                "Enti a3tini sabab !"
            ],

            "enti": [
                "Eni ? Chnowa 3malt ?",
                "9olli ya sahbi, nesma3 fik."
            ],

            "aide": [
                "TfaDhel ya sahbi, kifech najm n3awnek ?",
                "Ena houni bech n3awnek.",
                "Chnowa el mochkel ? N7awlou nal9awoulk 7al."
            ],

            "help": [
                "TfaDhel ! 9olli chnowa t7eb.",
                "I'm here to help you ya sahbi !"
            ],

            "merci": [
                "Men ghir mzeya ya ghali, heki khedmti !",
                "Avec plaisir sahbi , heki khedmti !!",
                "La chokr 3ala wajib, heki khedmti ! !",
                "Ahla w sahla, dima fel 5edma !"
            ],

            "thank you": [
                "You're welcome ya sahbi !",
                "Men ghir mzeya !",
                "Anytime ya ghali !"
            ],

            "n7ebek": [
                "Ena zeda n7ebek ",
                "L9adech men chatbot 9oltha hethy ?",
                "Love you too ya sahbi !"
            ],

            "s7i7": [
                "Ey s7i7 !",
                "Mrigel, fhemtni !",
                "Exactement ya boss !"
            ],

            "le": [
                "3lech le ? ",
                "Kifek t7eb ya sahbi."
            ],

            "ey": [
                "Ey chnowa ?",
                "Behy, kamel !",
                "Ey fhemtk."
            ],

            "far7an": [
                "Ya 3aychek ! Dima far7an inchallah ",
                "Chnowa sar ? 3andek 5bar behi ?",
                "El far7a dima ya sahbi !"
            ],

            "7zin": [
                "3lech ya sahbi ? Chnowa sar ?",
                "Ma t5alich 7aja t9ala9ek, kol chay yet3adda.",
                "E7ki m3aya, ena nesma3 fik."
            ],

            "9ala9": [
                "Rod belek ala rou7ek ya sahbi.",
                "Chwaya ra7a w kol chay yet7al.",
                "Chnowa 9ala9ek ?"
            ],

            "m3asseb": [
                "Hawen 3la rou7ek ya ghali.",
                "Chnowa 3assbek ?",
                "Chwaya calme w respire "
            ],

            "ta3eb": [
                "Erta7 chwaya ya sahbi.",
                "Ma tensach el noum w el ra7a.",
                "Rabi y9awik !"
            ],

            "wa7id": [
                "Ena houni n7ki m3ak ya sahbi ",
                "Ma fama 7atta mochkel, e7kili.",
                "A7ki chwaya, el wa9t y3addi."
            ],

            "ji3an": [
                "N3adiw commande ? ",
                "Chnia theb takel ?",
                "A3mel 3adhma w khobza, repas champion !",
                "Chwaya poulet w riz w twalli champion "
            ],

            "ji3ana": [
                "Haw rasi ",
                "A3melli sandwich w jibli m3ak !",
                "Ya latif, wa9tech bech takli ?"
            ],

            "makla": [
                "Chnia el plat el youm ?",
                "N7eb couscous tounsi ",
                "El makla el tounsia ma fama 7ad kifha !"
            ],

            "pizza": [
                "Pizza margherita wala 4 fromages ?",
                "Pizza t7el el mochkel kol ",
                "Jebli part m3ak !"
            ],

            "9ahwa": [
                "9ahwa noire w nbdaw nhar jdid ",
                "Cafe w programmation, combo parfait !",
                "T7ebha express wala capucin ?"
            ],

            "9raya": [
                "Chnowa ta9ra tawa ?",
                "A9ra taw bech terte7 ba3d ",
                "El 9raya hiya tari9ek lel mosta9bel !"
            ],

            "universite": [
                "El fac w les examens... histoire ma tkamalch ",
                "Chnowa el matiere eli ta9raha ?",
                "Rabi ynaj7ek ya sahbi !"
            ],

            "examen": [
                "Revision w tawakkol 3al Allah !",
                "Ma t5alich kol chay lel lekher",
                "Inchallah naj7a !"
            ],

            "prof": [
                "Chnowa 3malek el prof ? ",
                "Rabi y3inek m3a les profs !",
                "El prof dima 3andou surprise !"
            ],

            "note": [
                "Inchallah 20/20 !",
                "El mohem ta3allemt w 3malt eli 3lik.",
                "9addech jebt ?"
            ],

            "projet": [
                "Projet individuel wala en groupe ?",
                "Bchwaya bchwaya taw tkamlou.",
                "El important ta3mel plan w tebda !"
            ],

            "python": [
                "Python langage behi barcha ! ",
                "Python + café = programmation parfaite.",
                "Continue, taw twalli développeur behi !"
            ],

            "code": [
                "Keep coding ya boss ! ",
                "Bug wa7ed ma ywa9efch développeur !",
                "Debug w 3awed jareb !"
            ],

            "bug": [
                "Mouch bug, feature jdida ",
                "Chouf el console w 9olli chnowa el erreur.",
                "Debugging howa nos el programmation !"
            ],

            "javascript": [
                "JavaScript, el roi mta3 web !",
                "HTML CSS JS, trio behi barcha !"
            ],

            "sql": [
                "SELECT * FROM success WHERE effort = 100%;",
                "SQL y7eb les requêtes el mriglin "
            ],

            "html": [
                "HTML ybni structure mta3 el page !",
                "W CSS yjammelha !"
            ],

            "github": [
                "Push your code ya sahbi !",
                "Ma tensach ta3mel commit ",
                "Git commit -m 'I did my best' !"
            ],

            "gym": [
                "Yalla ya beast ! ",
                "No excuses, just consistency !",
                "Chnowa تمرنت el youm ?",
                "Protein, sommeil w training !"
            ],

            "muscle": [
                "Build muscle, not excuses !",
                "El progression tji b patience w consistency.",
                "Train hard, recover harder !"
            ],

            "chest": [
                "Chest day ? Bench press ya boss !",
                "Incline dumbbell press w focus 3al technique."
            ],

            "leg day": [
                "Never skip leg day !",
                "Squat w RDL, yalla !"
            ],

            "protein": [
                "Poulet, 3dham, thon... sources behin !",
                "Protein is important for muscle recovery "
            ],

            "game": [
                "Chnowa tal3eb tawa ?",
                "Gaming time ! ",
                "Ranked wala casual ?"
            ],

            "valorant": [
                "Bro, aim diff ! ",
                "One tap w barra !",
                "Radiant fi tri9 inchallah !"
            ],

            "noob": [
                "Mouch noob, juste warming up ",
                "Kol pro ken noob nhar men nharat !"
            ],

            "win": [
                "GG WP !",
                "Victory royale ! "
            ],

            "nokta": [
                "9alek fama chajra temchi fel 5rif, wa9afha el 7akem 3lech ? Temchi menghir wra9 ",
                "Bara sahbi dez doura !",
                "9alek fama tounsi w libi w dziri aaa yezi yezi khawa khawa !"
            ],

            "dh7akni": [
                "Clown 9odemek ? ",
                "Bara lel Gemini tawa ydha7kek !",
   
            ],

            "haha": [
                "chitha7ek fik ?",
                
            ],

            "": [
                "Hahahaha dima dha7ek !",
     
            ],

            "boring": [
                "A3mel haja jdida",
                "T7eb nokta ?",
                "Game time !"
            ],

            "s5oun": [
                "7el ak lmarw7a",
            ],

            "berd": [
                "s9ontri",
            ],

            "wa9t": [
                "El wa9t yjri !",
                "Ma tdaya3ch wa9tek."
            ],

            "au revoir": [
                "Besslema ya 7bib !",
                "Anastou ya ghali !",
                "Nchoufek ba3d !"
            ],

            "besslema": [
                "Besslema ya sahbi !",
                "Fi amen Allah !",
                "Take care ya ghali "
            ],

            "bye": [
                "Bye bye ya ghali !",
                "Nchoufek 3la 5ir !"
            ]
        }


    def get_response(self, message):

        message = message.lower().strip()

        for keyword, answers in self.responses.items():

            if keyword in message:
                return random.choice(answers)

        return random.choice([
            "Chta7ki ya sahbi hahahahaha ",
            "Ma fhemtikch, 3awed 9olli.",
            "Ya sahbi ma fhemt chay",
            "Ektebha bel s7i7.",
            "Hedhi jdida 3liya ",
           
        ])
