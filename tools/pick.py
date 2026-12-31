"the trailer for every film, chosen by eye. A row starting with * is the whole short film (no trailer exists). -> tools/trailers.json"
import json,sys; sys.path.insert(0,'tools'); import facts as X
T='''The Odyssey|f_bKjZeJBBI
La Bola Negra|lBVxKt0gKDY
You Can See Everything|HvW_N5p1q44
Wild Horse Nine|Haw_sznA5aQ
The Invite|OJ19I9q_hOQ
Project Hail Mary|m08TxIsFTRI
Possible Love|DiPecAOKdnw
The Debut|clyzHmBx43E
I Play Rocky|V_g_Ut0jO-0
Digger|qORTe1wW3Wg
Elsinore|SzopCeFAWF0
All of a Sudden|2AxtdPvDojA
Dune: Part Three|NdvqHc56lE0
Club Kid|guKEdb_iRXw
Fatherland|-I2-X9v-ogs
The Only Living Pickpocket in New York|iXA7BmrBBxs
Primetime|5fHXyqQOKL8
Obsession|gMC8kkwbIQQ
Disclosure Day|SCYT8vb2siQ
Rose|KrmkNoxS6t4
Fjord|0gdRZZVoinM
Being Heumann|CQp2pUXLvJk
Artificial|ufeJbTNq-BI
Mouse|sfvh4VZsFuY
Tender Loving Care|-CDgxJgiQY4
The Further Mis-Adventures of Cliff Booth|fJH-wfSXnWg
Wildwood|dtr5JL1zkiM
Coyote vs. Acme|kMsiD1Nky5I
Toy Story 5|c51ND9Hdbw0
Tangles|YhMv3LMznTA
Iron Boy|o8C3_DgvKPw
Ray Gunn|VL-xjzQFWsY
Hoppers|PypDSyIRRSs
Forgotten Island|a8RHqN93qfo
Shaun the Sheep: The Beast of Mossy Bottom|UZ46Smi6mOw
In Waves|pzg0OkKku2M
Minotaur|ZfVM9a8uT3g
Ben’Imana|c9R0E2ZN2sw
Coward|wF_pSyIW8I0
Filipiñana|Mq-7rJqNJ4I
Adult Supervision|hHpP0-f8UpM
The Dreamed Adventure|D0qtEXdMje0
Once upon a Time in the Middle East|TYKHXxCdGiU
Rehearsals for a Revolution|oWofWD4gdbE
Woman Unknown|FCVmR0PTBI4
NAZA|YIBRLEEaueo
Once upon a Time in Harlem|ESnX3LQbCVI
American Doctor|iHepAlk0r2M
Steal This Story, Please!|oeg6j97XERk
Ask E. Jean|SgyI8GStcao
The Bend in the River|1_CTqtFfrm0
Birds of War|NUR79tVVOv0
14th|xO92LnyDxQg
A Fox under a Pink Moon|fYmkhAyu_XQ
Musk|eY_8SyndC10
One in a Million|cvG3aJCfcdY
Remake|m013fvFSPRI
To Hold a Mountain|2-ZCKa6gnTs
Clarissa|sJAqmdXaM8U
Werwulf|cmjpadVj-Vk
The Bride!|IhgcUArO3Uo
Paper Tiger|MLwTyQOhBkw
Queen at Sea|UVyH8QYENxI
Your Mother Your Mother Your Mother|uEcoV-ngH38
Behemoth!|I6tMFYT9s7E
Backrooms|0HjdiohVOik
Wuthering Heights|3fLCdIYShEQ
I Love Boosters|I1xZegSgN8w
Michael|mbtgEE6rkxw
Wicker|fg4oXsFcdiI
Sense and Sensibility|mcrwcvad84U
The Devil Wears Prada 2|PMd1at7OwiE
Ebenezer|l_Ozo1xUgbU
The Eyes of Ghana|39-C_3DTROg
Tenzing|KkYCY5YR12U
Gregg Allman: The Music of My Soul|cJT3aUjPHv4
Maserati: The Brothers|0mjFjqUjrMQ
By Any Means|ej8pjisr0Pc
The Hunger Games: Sunrise on the Reaping|lYXtL5TreOE
Linda Perry: Let It Die Here|b1pj2ZiX_mQ
Tuner|rdlOZhl-nSA
Spider-Man: Brand New Day|8TZMtslA3UY
Godzilla Minus Zero|kw0YhiqOPFg
The Sheep Detectives|pyZI5oM6hWk
Star Wars: The Mandalorian and Grogu|IHWlvwu8t1w
Heart of the Beast|JFQcDFhNh4o
Gauze|f6mwMFzCFeU
Living with a Visionary|*3ExxMG7Z994
Because Today Is Saturday|5fUP2tKKO0E
God Is Shy|Pb-fBYkfbhM
Please|hlxSBtzmcQ8
Daughters of the Late Colonel|l3Ku8WnHpjk
Pigeons|pxHGDscugK0
Saba|AOtY_fnLXFs
The Undying Pain of Existence|VSVMsuRkMv4
18 Months|*9HbJ_DZzQ8E
Apart|6g1rp12JKW0
Danse Macabre|b1A4U37asVg
The End|kvRUErrZZpE
Paper Trail|VroU_c4GAcU
When the Sea Was Calm|7AJDiK1WJgc
The Baddest Speechwriter of All|gHV06F8JJKQ
Allies in Exile|*xzVrV8nvPYs
One Last Order|uxrhaidYnrw
The Hotline|XBY2ylbeOkM
The Tuners|Rdnl0A2z8IQ
Some Kind of Refuge|dA-EP_vkXSg
Listen|*r5dkc7uY__g
The Boys and the Bees|Hm1pRAcqStg
A Derailment|*vm_m-93yK7w
An Open Field|-9a1oiAXYH4
Outposts: Nothing Here Is Yours|oUvhk5gUL6M
They’re Here|PUMCdBd-qLQ
We Were Here|*EMSQtqUIlXY
Agnès|I12Q0qx8CTY
Coyotes|oxXfgfScYNk
Jazz Infernal|GJZvVVkn3tk
Agapito|XNREdj07h9U
The Dragon Letter|czmh8R-50_g
Callback|*7bNv23G0L-Y
Close Your Eyes Hind|JDzj-OJCi5g
For the Opponents|Huao4WaiFDw
Getar Hero|tBGzyaKNVPM'''
R={}
for l in T.split('\n'): f,v=l.split('|'); R[f]={'id':v.strip('*'),'film':v[0]=='*'}
if __name__=='__main__':
    print('unknown',[f for f in R if f not in X.F],'none',[f for f in X.F if f not in R]); json.dump(R,open('tools/trailers.json','w'),ensure_ascii=False,indent=0)
