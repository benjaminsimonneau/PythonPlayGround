
Régie publicitaire{
    AdServers{
        AdWizz{
            AudioServe{
                AdServer001 [label: AdServer]
            }
            AudioMax{
                SSP001 [label: SSP]
            }
        }
        Google{
            Google Ads Management [icon: google]{
                AdServer002 [label: AdServer]
                SSP002 [label : SSP]
            }
        }
        FreeWheel{
            SFX{
                AdServer003 [label: AdServer]
                SSP003 [label : SSP]
            }
        }
    }
    Manadge{
        Dashboarding001 [label: Dashboarding]
        Revenus publicitaires
    }
    Equipe Commerciale{
        PowerBI [icon: power-bi]{
            Mise à disposition rapports [color: pink]
        }
    }
    Administration des Ventes{
        EPilot{
            REV002 [label: "Revenus"]

        }
    }
    Revenue Management{
        Tableau001 [label: Tableau]{
            REV001 [label: "Revenus et positionnement"]
        }
    }
    POPRadio [color:pink]{

    }
    SAP[color:pink]{
        CLT002 [label: "Données client"]
    }
    BusinessObject[color:pink]{
        Dashboarding002 [label: Dashboarding]
    }
    Nelis[color:pink]{
        PROG002 [label: "Données de Programmation"]

    }
    Decibel[color:pink]{
        PROG001 [label: "Données de Programmation"]
        CLT001 [label: "Données client"]
    }
    Oracle Advertising[color:pink]{
        Audiences passées et prévisionnelles
        Tarfication ventes publicitaires
    }
}

Pôle Audio [color: pink]{
    CDN[icon: audio] {
        Flux Web Radio [color: pink]
        Flux Premium [color: pink]
    } 
    Contenus Podcast [color: pink]
    Traffic002 [color: pink, label: Traffic]{
        Logs001 [color: pink, label:"Logs téléchargements"]
        Logs002 [color: pink, label:"Logs écoutes"]
    }
    Audiences Certifiées [color: pink]
    Applications Mobiles NRJ [color: pink]
    Hébergement Audio NRJ [color: pink]
}

eNRJ{
    Junto[color: blue]{
        Remontees001 [label: "Remontées Data"]
    }
    Excel Poste D [icon: excel, color: darkgreen]{
        Stats001 [label: "Statistiques Insights"]
    }
    Back Office[color: pink]{
        Autres médias éditoriaux [color: pink]
    }
    Acquisition FTP via CRON
    Acquisition API via CRON
    Didomi[color: green]{
        Collecte
    }
    Piano Analytic[color: green]{
        Quanti [label: "Quanti (audiences, fréquences, visites, SEO, SEA)"]
        Stats017 [label: "Statistiques Paid Web"]
        Stats018 [label: "Analyses Consommations Audio"]
    }
    Tableau [icon: tableau, color: blue]{
        Dashboarding003 [label: Dashboarding]
    }
    Mogador AWS [icon: mariadb, color: green]{
        Metacontenus002 [label: "Meta Contenus"]
    }
    MongoDB [icon: mongodb, color: green]{
        Acquisition des contenus
    }
    ETL[color: green]{
        Dénormalisation des données
    }
    ElasticSearch [icon: elasticsearch, color: green]{
        Contenus vers Site Web NRJ
    }
    Redis [icon: redis, color: green]{
        Contenus en replay
    }
    Site Web NRJ [icon: http]
    Identity Provider[color: blue]{
        Acquisition des utilisateurs
    }
    SQL Server [icon: sql-server, color: green] {
        Base Gagnants
    }
    MySQL001 [label:"MySQL", icon: mysql, color: green]{
        Stockage des utilisateurs
    }
    Adjust[color: blue]{
        Remontees002 [label: "Remontées Data"]
    }
    Solutions Production Maison[color: pink]{
        Production Podcast
    }
    Excel Poste Fabrice [icon: excel, color: darkgreen]{
        Analyses Performance
    }
    CMS YouTube [icon: youtube, color: blue]{
        NRJ Hit Music Only
        NRJ Podcasts
    }
}

Pôle Études{
    Tableau Poste Feryal [icon: tableau, color: blue]{
        Reporting
        Industrialisation
    }
    Excel Poste Feryal [icon: excel, color: darkgreen]{
        Stats002 [label: "Statistiques Insights"] 
    }
    Excel Poste Charles [icon: excel, color: darkgreen]{
        Stats003 [label: "Analyses performances"] 
    }
}

Plateformes Externes{
    Télématique{
        Digital Virgo[color: blue]{
            Jeux [label:"Jeux, paiements par SMS"]
            Stats004 [label: Statistiques]
        }
        DV Live[color: blue]{
            Evenements [label:"Événements live par SMS"]
            Stats005 [label: Statistiques]
        }
    }
    Campagnes Paid{
        Meta [icon: meta, color: blue]{
            Analytic Campagnes Paid
        }
    }
    Diffusion Streaming{
        AudioMeans [icon:audio, color: blue]{
            Diff002 [label: "Diffusion RSS", icon: rss]
            Stats006 [label: "Statistiques Écoutes"]
            Monitoring
        }
        Streaming Audio [icon: audio, color: blue]{
            Spotify
            TuneIn [color: pink]
            Deezer
            PrimeMusic
        }
        YouTube [icon: youtube, color: blue]{
            YT001 [label: "Chaine NRJ"]{
                Diff001 [label: "Validation Diffusion"]
                Stats007 [label: Statistiques]
            }
            YT002 [label: "Chaine NRJ Podcasts"]{
                Diff003 [label: "Validation Diffusion"]
                Stats016 [label: Statistiques]
            }
        }
        IoT{
            Amazon Alexa [icon: alexa, color: blue]
        }
    }
    FAI Internet [icon: http, color: pink] {
        Bouygues Telecom [color: pink]{
            Stats008 [label: "Statistiques visionnages"]
            Stats009 [label: "Statistiques écoutes"]
        }
        Free [color: pink]{
            Stats010 [label: "Statistiques visionnages"]
            Stats011 [label: "Statistiques écoutes"]
        }
        Orange [color: pink]{
            Stats012 [label: "Statistiques visionnages"]
            Stats013 [label: "Statistiques écoutes"]
        }
        SFR [color: pink]{
            Stats014 [label: "Statistiques visionnages"]
            Stats015 [label: "Statistiques écoutes"]
        }
    }
    Audience001 [label: "Plateformes Audiences"]{
        MediaMétrie[color: blue]{
            Audience002 [label: "Audiences Antenne certifiées"]
        }
        ACPM[color: blue]{
            Audience003 [label: "Audiences Digital certifiées"]
        }
    }
    Stores{
        AppleStore [icon:apple,color: blue]{
            Logs003[label:"Logs Ecoutes"]
        }
        GooglePlayStore [icon:google-play,color: blue]{
            Logs004[label:"Logs Ecoutes"]
        }
    }
}

Web[icon: cloud]{
    Social Listening{
        TalkWalker[color: blue]{
            Mentions en temps réel
        }
    }
    Traffic001 [label: Traffic]{
        AT Internet[color: blue]{
            Consommation Sites et Applis
        }
    }
}

DSI[color: pink]{
    S3 [logo: amazon]
}