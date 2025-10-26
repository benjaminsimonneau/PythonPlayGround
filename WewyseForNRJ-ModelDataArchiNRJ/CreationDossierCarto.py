
import os
from collections import defaultdict

# === Entrée : structure sous forme de paires (parent, enfant) ===
relations = [
    ("Régie publicitaire", "AdServers"),
    ("AdServers", "AdWizz"),
    ("AdWizz", "AudioServe"),
    ("AudioServe", "AdServer"),
    ("AdWizz", "AudioMax"),
    ("AudioMax", "SSP"),
    ("AdServers", "Google"),
    ("Google", "Google Ads Management"),
    ("Google Ads Management", "AdServer"),
    ("Google Ads Management", "SSP"),
    ("AdServers", "FreeWheel"),
    ("FreeWheel", "SFX"),
    ("SFX", "AdServer"),
    ("SFX", "SSP"),
    ("Régie publicitaire", "Manadge"),
    ("Manadge", "Dashboarding"),
    ("Manadge", "Revenus publicitaires"),
    ("Régie publicitaire", "Equipe Commerciale"),
    ("Equipe Commerciale", "PowerBI"),
    ("PowerBI", "Mise à disposition rapports"),
    ("Régie publicitaire", "Administration des Ventes"),
    ("Administration des Ventes", "EPilot"),
    ("EPilot", "Revenus"),
    ("Régie publicitaire", "Revenue Management"),
    ("Revenue Management", "Tableau"),
    ("Tableau", "Revenus et positionnement"),
    ("Régie publicitaire", "POPRadio"),
    ("Régie publicitaire", "SAP"),
    ("SAP", "Données client"),
    ("Régie publicitaire", "BusinessObject"),
    ("BusinessObject", "Dashboarding"),
    ("Régie publicitaire", "Nelis"),
    ("Nelis", "Données de Programmation"),
    ("Régie publicitaire", "Decibel"),
    ("Decibel", "Données de Programmation"),
    ("Decibel", "Données client"),
    ("Régie publicitaire", "Oracle Advertising"),
    ("Oracle Advertising", "Audiences passées et prévisionnelles"),
    ("Oracle Advertising", "Tarfication ventes publicitaires"),
    ("Pôle Audio", "CDN"),
    ("CDN", "Flux Web Radio"),
    ("CDN", "Flux Premium"),
    ("Pôle Audio", "Contenus Podcast"),
    ("Pôle Audio", "Traffic"),
    ("Traffic", "Logs téléchargements"),
    ("Traffic", "Logs écoutes"),
    ("Pôle Audio", "Audiences Certifiées"),
    ("Pôle Audio", "Applications Mobiles NRJ"),
    ("Pôle Audio", "Hébergement Audio NRJ"),
    ("eNRJ", "Junto"),
    ("Junto", "Remontées Data"),
    ("eNRJ", "Excel Poste D"),
    ("Excel Poste D", "Statistiques Insights"),
    ("eNRJ", "Back Office"),
    ("Back Office", "Autres médias éditoriaux"),
    ("eNRJ", "Acquisition FTP via CRON"),
    ("eNRJ", "Acquisition API via CRON"),
    ("eNRJ", "Didomi"),
    ("Didomi", "Collecte"),
    ("eNRJ", "Piano Analytic"),
    ("Piano Analytic", "Quanti (audiences, fréquences, visites, SEO, SEA)"),
    ("Piano Analytic", "Statistiques Paid Web"),
    ("Piano Analytic", "Analyses Consommations Audio"),
    ("eNRJ", "Tableau"),
    ("Tableau", "Dashboarding"),
    ("eNRJ", "Mogador AWS"),
    ("Mogador AWS", "Meta Contenus"),
    ("eNRJ", "MongoDB"),
    ("MongoDB", "Acquisition des contenus"),
    ("eNRJ", "ETL"),
    ("ETL", "Dénormalisation des données"),
    ("eNRJ", "ElasticSearch"),
    ("ElasticSearch", "Contenus vers Site Web NRJ"),
    ("eNRJ", "Redis"),
    ("Redis", "Contenus en replay"),
    ("eNRJ", "Site Web NRJ"),
    ("eNRJ", "Identity Provider"),
    ("Identity Provider", "Acquisition des utilisateurs"),
    ("eNRJ", "SQL Server"),
    ("SQL Server", "Base Gagnants"),
    ("eNRJ", "MySQL"),
    ("MySQL", "Stockage des utilisateurs"),
    ("eNRJ", "Adjust"),
    ("Adjust", "Remontées Data"),
    ("eNRJ", "Solutions Production Maison"),
    ("Solutions Production Maison", "Production Podcast"),
    ("eNRJ", "Excel Poste Fabrice"),
    ("Excel Poste Fabrice", "Analyses Performance"),
    ("eNRJ", "CMS YouTube"),
    ("CMS YouTube", "NRJ Hit Music Only"),
    ("CMS YouTube", "NRJ Podcasts"),
    ("Pôle Études", "Tableau Poste Feryal"),
    ("Tableau Poste Feryal", "Reporting"),
    ("Tableau Poste Feryal", "Industrialisation"),
    ("Pôle Études", "Excel Poste Feryal"),
    ("Excel Poste Feryal", "Statistiques Insights"),
    ("Pôle Études", "Excel Poste Charles"),
    ("Excel Poste Charles", "Analyses performances"),
    ("Plateformes Externes", "Télématique"),
    ("Télématique", "Digital Virgo"),
    ("Digital Virgo", "Jeux, paiements par SMS"),
    ("Digital Virgo", "Statistiques"),
    ("Télématique", "DV Live"),
    ("DV Live", "Événements live par SMS"),
    ("DV Live", "Statistiques"),
    ("Plateformes Externes", "Campagnes Paid"),
    ("Campagnes Paid", "Meta"),
    ("Meta", "Analytic Campagnes Paid"),
    ("Plateformes Externes", "Diffusion Streaming"),
    ("Diffusion Streaming", "AudioMeans"),
    ("AudioMeans", "Diffusion RSS"),
    ("AudioMeans", "Statistiques Écoutes"),
    ("AudioMeans", "Monitoring"),
    ("Diffusion Streaming", "Streaming Audio"),
    ("Streaming Audio", "Spotify"),
    ("Streaming Audio", "TuneIn"),
    ("Streaming Audio", "Deezer"),
    ("Streaming Audio", "PrimeMusic"),
    ("Diffusion Streaming", "YouTube"),
    ("YouTube", "Chaine NRJ"),
    ("Chaine NRJ", "Validation Diffusion"),
    ("Chaine NRJ", "Statistiques"),
    ("YouTube", "Chaine NRJ Podcasts"),
    ("Chaine NRJ Podcasts", "Validation Diffusion"),
    ("Chaine NRJ Podcasts", "Statistiques"),
    ("Diffusion Streaming", "IoT"),
    ("IoT", "Amazon Alexa"),
    ("Plateformes Externes", "FAI Internet"),
    ("FAI Internet", "Bouygues Telecom"),
    ("Bouygues Telecom", "Statistiques visionnages"),
    ("Bouygues Telecom", "Statistiques écoutes"),
    ("FAI Internet", "Free"),
    ("Free", "Statistiques visionnages"),
    ("Free", "Statistiques écoutes"),
    ("FAI Internet", "Orange"),
    ("Orange", "Statistiques visionnages"),
    ("Orange", "Statistiques écoutes"),
    ("FAI Internet", "SFR"),
    ("SFR", "Statistiques visionnages"),
    ("SFR", "Statistiques écoutes"),
    ("Plateformes Externes", "Plateformes Audiences"),
    ("Plateformes Audiences", "MediaMétrie"),
    ("MediaMétrie", "Audiences Antenne certifiées"),
    ("Plateformes Audiences", "ACPM"),
    ("ACPM", "Audiences Digital certifiées"),
    ("Plateformes Externes", "Stores"),
    ("Stores", "AppleStore"),
    ("AppleStore", "Logs Ecoutes"),
    ("Stores", "GooglePlayStore"),
    ("GooglePlayStore", "Logs Ecoutes"),
    ("Web", "Social Listening"),
    ("Social Listening", "TalkWalker"),
    ("TalkWalker", "Mentions en temps réel"),
    ("Web", "Traffic Web"),
    ("Traffic Web", "AT Internet"),
    ("AT Internet", "Consommation Sites et Applis"),
    ("DSI", "S3")
]

# 🔧 Nettoyage des noms
def clean_name(name):
    return "".join(c for c in name if c not in r'\/:*?"<>|').strip()

# 🧱 Construire la hiérarchie
tree = defaultdict(list)
all_children = set()

for parent, child in relations:
    parent_clean = clean_name(parent)
    child_clean = clean_name(child)
    tree[parent_clean].append(child_clean)
    all_children.add(child_clean)

# 🔍 Trouver les racines
all_parents = set(tree.keys())
roots = list(all_parents - all_children)

if not roots:
    raise Exception("❌ Aucune racine trouvée.")

# 📁 Base du projet
base_dir = "structure_dossiers_eraser"
os.makedirs(base_dir, exist_ok=True)

# ✅ Création limitée à deux niveaux (racine + enfant direct)
def create_dirs_limited(root):
    root_path = os.path.join(base_dir, root)
    try:
        os.makedirs(root_path, exist_ok=True)
        print(f"✅ Racine créée : {root_path}")
    except Exception as e:
        print(f"❌ Erreur racine : {root_path} → {e}")

    for child in tree.get(root, []):
        child_path = os.path.join(root_path, child)
        try:
            os.makedirs(child_path, exist_ok=True)
            print(f"  └── ✅ Enfant créé : {child_path}")
        except Exception as e:
            print(f"  └── ❌ Erreur enfant : {child_path} → {e}")

# 🔁 Création pour chaque racine
for root in roots:
    create_dirs_limited(clean_name(root))

print("\n🎉 Création (2 niveaux) terminée.")