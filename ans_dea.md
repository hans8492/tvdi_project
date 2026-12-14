## eda.data1.py 輸出結果
PS C:\Users\User\Desktop\tvdi專題\tvdi_project> (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& c:\Users\User\Desktop\tvdi專題\tvdi_project\.venv\Scripts\Activate.ps1)
(tvdi_project) PS C:\Users\User\Desktop\tvdi專題\tvdi_project> & 'c:\Users\User\Desktop\tvdi專題\tvdi_project\.venv\Scripts\python.exe' 'c:\Users\User\Desktop\tvdi專題\tvdi_project\eda_data1.py'

==================== 1. 總覽 ====================
列數：23635　欄數：21
                               型態   缺值數   缺值%
AppID                       int64     0  0.00
Name                          str     0  0.00
Release date                  str     0  0.00
Estimated owners              str     0  0.00
Peak CCU                    int64     0  0.00
Price                     float64     0  0.00
Discount                  float64     6  0.03
DLC count                   int64     0  0.00
Supported languages           str     0  0.00
Full audio languages          str     0  0.00
Positive                    int64     0  0.00
Negative                    int64     0  0.00
Achievements                int64     0  0.00
Recommendations             int64     0  0.00
Average playtime forever    int64     0  0.00
Median playtime forever     int64     0  0.00
Categories                    str     0  0.00
Genres                        str    60  0.25
Tags                          str  2044  8.65
Initial price             float64     0  0.00
price_source                  str     0  0.00
重複 AppID 筆數： 0

==================== 2. 目標分布（分鐘） ====================
count      23635.00
mean         795.67
std        25399.99
min            1.00
1%             1.00
5%             9.00
25%           82.00
50%          206.00
75%          385.00
95%         1457.60
99%         5373.48
max      3429544.00
偏度（原始）： 117.39
偏度（log1p）： -0.39

==================== 3. 數值欄位 ====================
無法解析的發售日期筆數： 0
                       count     mean      std  min     1%     5%      25%      50%     75%      95%      99%      max
initial_price        23635.0    11.99    11.89  0.0    0.0    0.0     3.99     9.95    16.8    34.95    59.97    299.9
achievements         23635.0    43.02   261.90  0.0    0.0    0.0     0.00    19.00    37.0    86.00   228.32   9821.0
dlc_count            23635.0     1.56    26.56  0.0    0.0    0.0     0.00     0.00     1.0     5.00    20.00   3703.0
num_languages        23635.0     6.19     8.80  0.0    1.0    1.0     1.00     4.00     9.0    16.00    29.00    103.0
num_audio_languages  23635.0     1.78     6.91  0.0    0.0    0.0     0.00     1.00     2.0     6.00    16.00    103.0
days_since_release   23635.0  2758.27  1502.25  4.0  368.0  539.7  1460.00  2873.00  3804.0  5165.00  6675.00  10759.0

--- initial_price：最大 10 筆 ---
  AppID                                Name  initial_price
 253670               Aartform Curvy 3D 3.0         299.90
 999660   SAMURAI SHODOWN NEOGEO COLLECTION         266.60
 860670 ❂ Hexaluga ❂ Dungeons and Hunting ☠         199.99
 865940     SNK 40th ANNIVERSARY COLLECTION         199.93
1526600                             MaJiang         160.00
 248170                Clickteam Fusion 2.5          99.99
2394350 aerofly RC 10 - RC Flight Simulator          99.99
1774380                       Cine Tracer 2          89.99
1076160          Command: Modern Operations          79.99
1775550    Gary Grigsby's War in the East 2          79.98
--- initial_price：最小 10 筆 ---
  AppID                               Name  initial_price
 334030                         Epic Arena            0.0
 671700               Dead Horizon: Origin            0.0
 514970                    Drive Megapolis            0.0
3174070      Texas Hold'em Poker: Pokerist            0.0
 478980                Mansions of Madness            0.0
 316030         Disney Alice in Wonderland            0.0
 404480   SC2VN - The eSports Visual Novel            0.0
3105890                             PIONER            0.0
 783050 Bear With Me - Collector's Edition            0.0
1290260     Dark Roll: Free Kick Challenge            0.0

--- achievements：最大 10 筆 ---
 AppID                                        Name  achievements
573060                                  LOGistICAL          9821
640310                               Drive-By Hero          5394
444930                            Zaccaria Pinball          5000
585830                             Ninja Stealth 2          5000
850050                      Achievement Idler: Red          5000
693250                                   Panda Run          5000
655100                                       Oik 3          5000
658430 Professor Watts Word Search: Into The Ocean          5000
687490           Trivia Vault: Super Heroes Trivia          5000
712010                        Chevo Lurker: Exodus          5000
--- achievements：最小 10 筆 ---
  AppID                             Name  achievements
 375510            New kind of adventure             0
 558660               it's always monday             0
 716870                     Gravity Ball             0
2725090     HER TREES : THE PUZZLE HOUSE             0
 306200              The Happy Hereafter             0
2287970                 Dungeon's Legion             0
2094070                     Quest Master             0
 434920                    Last Heroes 2             0
 850500          Slum Ball VR Tournament             0
 260730 Desperados: Wanted Dead or Alive             0

--- dlc_count：最大 10 筆 ---
  AppID                                            Name  dlc_count
1196310                             Fantasy Grounds VTT       3703
 221680 Rocksmith® 2014 Edition REMASTERED LEARN & PLAY        967
  24010                         Train Simulator Classic        782
 838380                                 DEAD OR ALIVE 6        461
1784570                  Trainz Railroad Simulator 2022        316
1333350                                    Angel Legion        314
 553520                  Trainz Railroad Simulator 2019        272
 620980                                      Beat Saber        261
1446780                             MONSTER HUNTER RISE        252
 314160     Microsoft Flight Simulator X: Steam Edition        234
--- dlc_count：最小 10 筆 ---
  AppID                         Name  dlc_count
 375510        New kind of adventure          0
 914710                 Cat Quest II          0
1527880        Darkness Under My Bed          0
 558660           it's always monday          0
1712890            Desolation Tycoon          0
 716870                 Gravity Ball          0
1477330               Soulestination          0
2725090 HER TREES : THE PUZZLE HOUSE          0
 306200          The Happy Hereafter          0
2287970             Dungeon's Legion          0

--- num_languages：最大 10 筆 ---
  AppID                         Name  num_languages
2725090 HER TREES : THE PUZZLE HOUSE            103
 692200             aMAZE Dark Times            103
2193650                   SEX HELL 👹            103
 593640                     Papetura            103
 673800                      Zup! XS            103
1836120                  QUICKERFLAK            103
3399950                  Your Mother            103
 898450           UBERMOSH:SANTICIDE            103
1181000               UBERMOSH:OMEGA            103
 658550                  Zup! Zero 2            103
--- num_languages：最小 10 筆 ---
  AppID                    Name  num_languages
 654970            Numberline 2              0
 375510   New kind of adventure              1
 558660      it's always monday              1
1712890       Desolation Tycoon              1
 716870            Gravity Ball              1
 485430            NAL Is Alive              1
2094070            Quest Master              1
 434920           Last Heroes 2              1
 850500 Slum Ball VR Tournament              1
 764470               Gear Path              1

--- num_audio_languages：最大 10 筆 ---
  AppID               Name  num_audio_languages
 692200   aMAZE Dark Times                  103
 593640           Papetura                  103
 673800            Zup! XS                  103
1836120        QUICKERFLAK                  103
 898450 UBERMOSH:SANTICIDE                  103
1181000     UBERMOSH:OMEGA                  103
 658550        Zup! Zero 2                  103
 640380     UBERMOSH Vol.5                  103
 864300              qop 3                  103
1026820      Coloring Game                  103
--- num_audio_languages：最小 10 筆 ---
  AppID                                  Name  num_audio_languages
1025440                    Fantasy General II                    0
 688420             Bad North: Jotunn Edition                    0
 334030                            Epic Arena                    0
1110050                        Evan's Remains                    0
 375510                 New kind of adventure                    0
3371770                         Funguys Swarm                    0
1555110 Chasing Tails ~A Promise in the Snow~                    0
 914710                          Cat Quest II                    0
1712890                     Desolation Tycoon                    0
1477330                        Soulestination                    0

--- days_since_release：最大 10 筆 ---
 AppID                      Name  days_since_release
282010      Carmageddon Max Pack               10759
232770                    POSTAL               10622
    70                 Half-Life               10252
    50 Half-Life: Opposing Force                9905
 65540                  Gothic 1                9405
   130     Half-Life: Blue Shift                9327
200960               Geneforge 1                9144
 40990                     Mafia                8874
200980               Geneforge 2                8567
259340        Chicken Shoot Gold                8444
--- days_since_release：最小 10 筆 ---
  AppID                                        Name  days_since_release
4738100                           10 Million Pixels                   4
3384600 Professor Layton and the New World of Steam                   5
2916700                Attack on Titan 3 / A.O.T. 3                   5
4150720                      Drunken Goddess Reflux                   6
5138990                                   Unharvest                   7
5376840      Alt Video - Personal Retro Video Store                   7
4207470                                 Void Sirens                   9
2272360            Warhammer 40,000: Dawn of War IV                  11
3890260                                   Edenwound                  13
3098070                       Cinema Simulator 2027                  14

==================== 缺原價的遊戲 ====================
Empty DataFrame
Columns: [AppID, Name, Price, Discount, Initial price, price_source]
Index: []

完成，圖表在：C:\Users\User\Desktop\tvdi專題\tvdi_project\eda_output