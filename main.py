import discord
from discord.ext import commands
from discord.ui import Button, View
import random
import os

# ==================== TOKEN ====================
DISCORD_TOKEN = os.getenv("MTUwMzYwNTQwNTU0MzAzOTA1Ng.GqXP0Y.R9WXNRQRWl6HwLwMtshsmmHUVWqjpADlWdZgOI", "MTUwMzYwNTQwNTU0MzAzOTA1Ng.GqXP0Y.R9WXNRQRWl6HwLwMtshsmmHUVWqjpADlWdZgOI")
# ===============================================

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix=["!", "T"], intents=intents)

# ដាក់ Link GIF ទាំងអស់នៅទីនេះ (ចៃដន្យរាល់ដង)
VAI_GIFS = [
    "https://i.pinimg.com/originals/fc/c9/10/fcc9106adc3171e13f1364e34c95e523.gif",
    "https://i.pinimg.com/originals/2f/0f/82/2f0f82e4fb0dee8efd75bee975496eab.gif",
    "https://i.pinimg.com/originals/02/4b/35/024b359517a272d10b26f703c37e5c28.gif",
    "https://i.pinimg.com/originals/b6/e3/9e/b6e39e693be3968d212b0fe5754f85db.gif",
    "https://i.pinimg.com/originals/0a/74/24/0a7424281e121c4a17f2c2642aa2010d.gif",
    "https://i.pinimg.com/originals/a5/5c/d2/a55cd256002bbdf32ee8bf76683798a5.gif",
    "https://i.pinimg.com/originals/56/87/99/568799ded41fed64cc227b8f467332c0.gif",
    "https://i.pinimg.com/originals/08/d5/91/08d59115f268d78f5375f7b13fe1cece.gif",
    "https://i.pinimg.com/originals/a4/4e/59/a44e59ce164f92f614292720a8882205.gif",
    "https://i.pinimg.com/originals/90/4f/1d/904f1d35ef823d342c9f760089f30aa1.gif",
    "https://i.pinimg.com/originals/c3/d9/d1/c3d9d19aaefe8cdb801d9de557138d58.gif",
    "https://i.pinimg.com/originals/4b/8b/5c/4b8b5c1555a5bf4ecc8e021084cb1991.gif",
    "https://i.pinimg.com/originals/12/2d/46/122d469b39b533d9490334d681d6c11a.gif",
    "https://i.pinimg.com/originals/a4/bf/43/a4bf43fb596a528eee07e17cb32405c9.gif",
    "https://i.pinimg.com/originals/b6/d8/a8/b6d8a83eb652a30b95e87cf96a21e007.gif",
    "https://i.pinimg.com/originals/39/2d/20/392d20cdaba1dbfbd98d7dc076e6a301.gif",
]

# ==================== GIF តាមកម្រិតស្នេហ៍ ====================
# កម្រិត ១: 90-100% (ស្នេហ៍ខ្លាំង)
LUV_GIFS_90 = [
    "https://i.pinimg.com/originals/99/58/d1/9958d161d49f9977d02890fa2050c47a.gif",
    "https://i.pinimg.com/originals/71/7b/40/717b40134f09666043c8b2775dcbef36.gif",
    "https://i.pinimg.com/originals/4f/f4/76/4ff47683f092e79e2df54174abcdd3d7.gif",
]

# កម្រិត ២: 70-89% (ស្នេហ៍ច្រើន)
LUV_GIFS_70 = [
    "https://i.pinimg.com/originals/47/5b/86/475b860e9c3ff74f678ef9073051cec0.gif",
    "https://i.pinimg.com/originals/fa/ae/32/faae32dc5b2099875d71b1eb62e27c60.gif",
    "https://i.pinimg.com/originals/e9/44/1f/e9441f5ac7730b939947a1f21017d95d.gif",
]

# កម្រិត ៣: 50-69% (ស្នេហាលូតលាស់)
LUV_GIFS_50 = [
    "https://i.pinimg.com/originals/07/90/9a/07909a597dc2623e4a572b078b725f8c.gif",
    "https://i.pinimg.com/originals/1f/fb/86/1ffb862ff83d8b68d74a8245b3915bc2.gif",
    "https://i.pinimg.com/originals/88/de/a1/88dea1be7fe423cbb7d28aa2669888da.gif",
]

# កម្រិត ៤: 30-49% (នៅមានឱកាស)
LUV_GIFS_30 = [
    "https://i.pinimg.com/originals/50/1c/6b/501c6b26d450c96c12bc9c7eee593336.gif",
    "https://i.pinimg.com/originals/20/ec/fa/20ecfae4bd95cfbbdb8eb93c6d60bace.gif",
    "https://i.pinimg.com/originals/9b/b1/d1/9bb1d173ce2da429a68281d344f4f2c3.gif",
]

# កម្រិត ៥: 0-29% (រកស្នេហ៍ថ្មី)
LUV_GIFS_0 = [
    "https://i.pinimg.com/originals/af/04/a0/af04a07b0b0cdd5c58eb9cad5d066378.gif",
    "https://i.pinimg.com/originals/e8/4b/a0/e84ba0213ba5f8527c476f02530fcc87.gif",
    "https://i.pinimg.com/originals/4f/80/35/4f8035a37b017fff67960e466d004094.gif",
]
# ==============================================================

# ==================== !sad (តេស្តភាពសោកសៅ — GIF តាម %sad) ====================
SAD_GIFS_LOW = [  # 0% - 39% (សប្បាយ/ធម្មតា)
    "https://i.pinimg.com/originals/03/f6/a2/03f6a22ac49b04be9ab187edb1598554.gif",
    "https://i.pinimg.com/originals/79/44/27/7944275e37e4ee7f672f565ad4499844.gif",
    "https://i.pinimg.com/originals/66/cf/bc/66cfbc161d8a27178d87f3a05cdb3c8a.gif",
    "https://i.pinimg.com/originals/3c/4e/23/3c4e237617542729e1bb8d36c64e3611.gif",
    "https://i.pinimg.com/originals/4b/e0/bc/4be0bc16923d060d5226b01d2f218baa.gif",
    "https://i.pinimg.com/originals/f6/92/fe/f692fea6ed572173b903b4004cd4ba36.gif",
    "https://i.pinimg.com/originals/bf/64/b5/bf64b5b2e7d85ace6ecb660aaa8acf3e.gif",
    "https://i.pinimg.com/originals/b7/57/d3/b757d35971d2aa9b8948885dfdfc6191.gif",
    
]
SAD_GIFS_MID = [  # 40% - 69% (សោកសៅមធ្យម)
    "https://i.pinimg.com/originals/30/bf/a0/30bfa00d858f85dd9bd0282b1f76f06e.gif",
    "https://i.pinimg.com/originals/9d/4b/47/9d4b47fafa976ec95c4ccc4af4cd68ba.gif",
    "https://i.pinimg.com/originals/9c/79/6d/9c796da8bcd9b88ccf2f58228ec17e20.gif",
    "https://i.pinimg.com/originals/a9/78/be/a978be9b31af451f88592a77163769ba.gif",
    "https://i.pinimg.com/originals/2c/76/fa/2c76fa5a45e93baf096990028107c1a6.gif",
    "https://i.pinimg.com/originals/eb/4a/38/eb4a3842aca2d07bc7e0a29fe4665403.gif",
    "https://i.pinimg.com/originals/97/ff/2f/97ff2fbc7f1bbc297878758f7bf45de1.gif",
]
SAD_GIFS_HIGH = [  # 70% - 100% (សោកសៅខ្លាំង/យំ)
    "https://i.pinimg.com/originals/b3/f4/20/b3f420fc3b5c1cdfbbe993827088c378.gif",
    "https://i.pinimg.com/originals/24/d2/0e/24d20eb8a6a028856bbda82e61b7bd07.gif",
    "https://i.pinimg.com/originals/76/30/7e/76307e673b8f201987d379c58f0e4838.gif",
    "https://i.pinimg.com/originals/0d/95/24/0d9524e1a5af371a62898b7dad4e0948.gif",
    "https://i.pinimg.com/originals/df/bb/c3/dfbbc37a6b6d27336e642f446e465ffb.gif",
    "https://i.pinimg.com/originals/bb/6e/e7/bb6ee748460d57e7b21aa309f51e7de7.gif",
]

sad_history = []
SAD_MAX_HISTORY = 10

def get_random_sad_gif(sad_percent):
    global sad_history
    # ជ្រើសរើស list តាមភាគរយ
    if sad_percent >= 70:
        gif_list = SAD_GIFS_HIGH
    elif sad_percent >= 40:
        gif_list = SAD_GIFS_MID
    else:
        gif_list = SAD_GIFS_LOW

    # ការពារកុំឲ្យចេញដដែលៗ
    available = [g for g in gif_list if g not in sad_history]
    if not available:
        sad_history = []
        available = gif_list.copy()
    selected = random.choice(available)
    sad_history.append(selected)
    if len(sad_history) > SAD_MAX_HISTORY:
        sad_history.pop(0)
    return selected

# ==================== Random Answers (!nh) ====================
RANDOM_ANSWERS = [
    "បើអ្នកចង់បានមនុស្សស្មោះ កុំទៅរកនៅណាឆ្ងាយ ព្រោះមនុស្សស្មោះនៅក្នុង server ហ្នឹងច្រើនណាស់!",
    "ខ្ញុំមិនស្ដាយដែលបានស្រឡាញ់អ្នកទេ តែស្ដាយដែលភ្លេចស្រឡាញ់ខ្លួនឯង ដើម្បីអ្នក។",
    "អនុញ្ញាតឲ្យខ្លួនឯងសើចមួយ ហាហាហាហា",
    "អនុញ្ញាតឲ្យខ្លួនឯងមានសង្សារ ១០ នាក់",
    "កុំបន្ទោសខ្លួនឯងថាលេងហ្គេមអន់ ព្រោះអ្នកលេងអន់មែន",
    "ឈឺបំផុត មិនមែនពេលគេបែកពីយើងទេ តែពេលដឹងថាគេលែងមានចិត្តតាំងពីយូរមកហើយ។",
    "មនុស្សដែលធ្លាប់សន្យាថាមិនទៅណា បែរជាជាមនុស្សដំបូងដែលចាកចេញ។",
    "បងឯងមិនលក់ទូរស័ព្ទទិញថ្នាំជក់ទៅ!!",
    "ខ្ញុំមិនបានឈឺចាប់ព្រោះអ្នកចាកចេញទេ តែឈឺចាប់ព្រោះអ្នកអាចរស់នៅដោយគ្មានខ្ញុំបានយ៉ាងងាយ។",
    "អ្នកធ្លាប់ជាមនុស្សដែលខ្ញុំខ្លាចបាត់បង់បំផុត តែចុងក្រោយអ្នកបែរជាជាមនុស្សដែលធ្វើឱ្យខ្ញុំបាត់បង់ខ្លួនឯង។",
    "ខ្ញុំចាំគ្រប់ពាក្យសន្យារបស់អ្នក តែអ្នកប្រហែលភ្លេចសូម្បីតែថាធ្លាប់មានខ្ញុំ។",
    "អ្វីដែលឈឺបំផុត គឺខ្ញុំនៅតែស្រឡាញ់អ្នក ទាំងដឹងថាអ្នកមិនចង់បានខ្ញុំទៀត។",
    "ខ្ញុំមិនយំដោយសារអ្នកមានអ្នកថ្មីទេ ខ្ញុំយំព្រោះអ្វីដែលយើងធ្លាប់មាន បែរជាគ្មានន័យសម្រាប់អ្នក។",
    "មនុស្សដែលធ្លាប់ប្រាប់ថាមិនចង់បាត់បង់ខ្ញុំ បែរជាជាមនុស្សដំបូងដែលបោះបង់ខ្ញុំ។",
    "ខ្ញុំខំរក្សាអ្នកទាំងពីរដៃ តែអ្នកបែរជាចង់ចាកចេញតាំងពីយូរមកហើយ។",
    "ពេលអ្នកទៅរកសុភមង្គលជាមួយគេ ខ្ញុំនៅទីនេះកំពុងព្យាយាមប្រមូលបេះដូងដែលអ្នកបំបែក។",
    "ខ្ញុំមិនដែលសុំឱ្យអ្នកស្រឡាញ់ខ្ញុំអស់មួយជីវិតទេ គ្រាន់តែកុំធ្វើឱ្យខ្ញុំមានអារម្មណ៍ថាការស្រឡាញ់របស់ខ្ញុំគ្មានតម្លៃ។",
    "ឈឺចាប់ណាស់ ពេលមនុស្សដែលយើងចង់និយាយជាមួយបំផុត បែរជាក្លាយជាមនុស្សដែលយើងមិនហ៊ានរំខាន។",
    "ខ្ញុំធ្លាប់គិតថាខ្ញុំជាផ្នែកមួយនៃអនាគតអ្នក តែចុងក្រោយខ្ញុំគ្រាន់តែជាអតីតកាលមួយដែលអ្នកចង់បំភ្លេច។",
    "អ្នកមិនចាំបាច់និយាយថាឈប់ស្រឡាញ់ខ្ញុំទេ គ្រាន់តែការមិនអើពើរបស់អ្នកក៏គ្រប់គ្រាន់ឱ្យខ្ញុំយល់ហើយ។",
    "ខ្ញុំចាញ់មនុស្សដែលអ្នកស្រឡាញ់ មិនមែនព្រោះគេល្អជាងខ្ញុំទេ តែព្រោះបេះដូងអ្នកជ្រើសរើសគេ។",
    "ខ្ញុំសោកស្តាយដែលធ្លាប់ដាក់អ្នកជាអាទិភាព ខណៈដែលខ្ញុំមិនដែលជាជម្រើសដំបូងរបស់អ្នក។",
    "ពេលខ្លះ ខ្ញុំចង់ត្រឡប់ទៅថ្ងៃដំបូងដែលបានជួបអ្នក ដើម្បីប្រាប់ខ្លួនឯងថា កុំស្រឡាញ់មនុស្សម្នាក់នេះខ្លាំងពេក។",
    "អ្វីដែលសម្លាប់ក្តីសង្ឃឹមខ្ញុំ មិនមែនការបែកគ្នាទេ តែជាការមើលឃើញអ្នកមានសុភមង្គលដោយគ្មានខ្ញុំ។",
    "ខ្ញុំធ្លាប់រង់ចាំសារពីអ្នករាល់ថ្ងៃ តែឥឡូវសូម្បីតែឃើញឈ្មោះអ្នក ក៏ធ្វើឱ្យខ្ញុំឈឺចាប់។",
    "អ្នកអាចចាប់ផ្តើមស្នេហាថ្មីក្នុងមួយថ្ងៃ តែខ្ញុំត្រូវការពេលមិនដឹងប៉ុន្មានថ្ងៃ ដើម្បីរៀនរស់ដោយគ្មានអ្នក។",
    "ខ្ញុំមិនខ្លាចការនៅម្នាក់ឯងទេ ខ្ញុំខ្លាចការនឹកមនុស្សម្នាក់ដែលមិននឹកយើងសូម្បីមួយវិនាទី។",
    "ថ្ងៃដែលខ្ញុំឈប់សួររកអ្នក មិនមែនមានន័យថាខ្ញុំលែងនឹកទេ តែមានន័យថាខ្ញុំអស់កម្លាំងនឹងការឈឺចាប់ហើយ។",
    "ស្នេហ៍ម្ខាងវាដូចជាលេងល្បែងស៊ីសងតែម្នាក់ឯង ដល់ចប់គេយកលុយឯងទៅ ឯងនៅតែទះដៃអបអរគេទៀត",
    "ពាក្យថា Forever របស់អ្នក ប្រហែលមានន័យត្រឹមតែមួយរយៈពេលប៉ុណ្ណោះ។",
    "នៅក្បែរគេ តែគេមិនដែលជ្រើសរើសយើង។",
    "ខ្ញុំនៅតែចាំគ្រប់យ៉ាង តែគេវិញសូម្បីតែឈ្មោះខ្ញុំ ក៏ប្រហែលជាភ្លេចហើយ។",
    "ខ្ញុំមិនដែលខ្វះស្នេហាឱ្យគេទេ តែគេខ្វះចិត្តសម្រាប់ទទួលស្នេហាពីខ្ញុំ។",
    "ខ្ញុំចង់ក្លាយជាមនុស្សពិសេសរបស់គេ តែគេចង់បានមនុស្សម្នាក់ផ្សេង។",
    "ខ្ញុំសង្ឃឹមថាថ្ងៃណាមួយគេនឹងមើលឃើញខ្ញុំ តែគេបែរជាមើលឃើញតែមនុស្សម្នាក់នោះ។",
    "ខ្ញុំចង់នៅក្នុងអនាគតរបស់គេ តែគេមានអ្នកផ្សេងនៅក្នុងអនាគតនោះរួចហើយ។",
    "មិនមែនមិននឹកទេ គ្រាន់តែមិនមានសិទ្ធិនឹក។",
    "អ្វីដែលឈឺបំផុត គឺខ្ញុំចង់បានគេប៉ុណ្ណា ក៏មិនអាចប្រកួតឈ្នះមនុស្សដែលគេស្រឡាញ់បានដែរ។",
    "គេមានអ្នកថ្មី តែខ្ញុំនៅមានអនុស្សាវរីយ៍ចាស់។",
    "ខ្ញុំខំរក្សាមនុស្សម្នាក់ដែលកំពុងខំរកផ្លូវចាកចេញពីខ្ញុំ។",
    "💔 ស្រឡាញ់គេ តែគេមានអ្នកថ្មី",
    "ប្អូនៗត្រូវចាំថា សៀវភៅមួយក្បាល និងក្បាលមួយសៀវភៅ គឺខុសគ្នា",
    "បើការចាកចេញរបស់ខ្ញុំធ្វើឲ្យអ្នកសប្បាយចិត្ត ខ្ញុំនឹងមិនទៅណាទាំងអស់",
    "បើស្រឡាញ់ខ្ញុំ ថែរក្សាខ្ញុំផង ប្រយ័ត្នថៃយកទៅបាត់",
    "អ្នកខ្លះនៅមុខយើងធ្វើធម្មតាដូចអ្នកដទៃ តែនៅក្រោយខ្នងយើង លួចស្រឡាញ់យើង",
    "លេងហ្គេមត្រូវចេះជេរគ្នា បើយើងមិនជេរគេទេ នោះគេនិងជេរយើង",
    "សូមបែងចែកឲ្យច្បាស់រវាងនិយាយត្រង់ និងនិយាយមិនចេះគិត",
    "ខ្ញុំស្រឡាញ់អ្នក ប៉ុន្តែអ្នកស្រឡាញ់អ្នកផ្សេង",
    "ថាខ្ញុំល្ងង់ក៏បាន ព្រោះខ្ញុំពិតជាល្ងង់មែន!",
    "ខ្ញុំមិនខ្លាចការបែកគ្នាទេ តែខ្លាចការក្លាយជាមនុស្សមិនស្គាល់គ្នា។",
    "ស្រឡាញ់ខ្លាំងប៉ុណ្ណា ក៏មិនប្រាកដថាគេនឹងនៅជាមួយយើងដល់ថ្ងៃចុងក្រោយ។",
    "មនុស្សខ្លះចូលមកក្នុងជីវិត ដើម្បីបង្រៀនយើងពីរបៀបឈឺចាប់។",
    "ខ្ញុំមិនបានផ្លាស់ប្ដូរទេ គ្រាន់តែលែងហ៊ានស្រឡាញ់ដូចមុន។",
    "ខ្ញុំស្រឡាញ់អ្នកដោយស្មោះ តែអ្នកបែរជាស្រឡាញ់គេដោយមិនខ្វល់ពីខ្ញុំ។",
    "ខ្ញុំចង់ក្លាយជាមនុស្សសំខាន់ក្នុងជីវិតអ្នក តែមិនមែនជាមនុស្សដែលអ្នកនឹកឃើញចុងក្រោយទេ។",
    "ឈឺចាប់បំផុត គឺឃើញមនុស្សដែលយើងស្រឡាញ់ កំពុងស្រឡាញ់អ្នកផ្សេង។",
    "ខ្ញុំមិនដែលសុំឱ្យអ្នកស្រឡាញ់ខ្ញុំវិញទេ គ្រាន់តែចង់ឱ្យអ្នកដឹងថាខ្ញុំស្រឡាញ់អ្នកប៉ុណ្ណា។",
    "ពេលខ្លះ ការនៅស្ងៀមមិនមែនមិនឈឺទេ តែគ្រាន់តែមិនដឹងថាត្រូវនិយាយអ្វី។",
    "ខ្ញុំអាចញញឹមនៅចំពោះមុខអ្នក តែអ្នកមិនដឹងថាខ្ញុំយំក្នុងចិត្តប៉ុន្មានដងទេ។",
    "មិនមែនខ្ញុំមិនអាចបំភ្លេចអ្នកទេ តែអនុស្សាវរីយ៍របស់យើងនៅតែធ្វើឱ្យខ្ញុំឈប់នឹកមិនបាន។",
    "ខ្ញុំច្រណែននឹងមនុស្សដែលអ្នកស្រឡាញ់ ព្រោះគេបាននៅក្បែរអ្នកក្នុងកន្លែងដែលខ្ញុំចង់នៅ។",
    "អ្វីដែលខ្ញុំខ្លាចបំផុត គឺថ្ងៃមួយអ្នកក្លាយជាមនុស្សដែលខ្ញុំមិនអាចហៅថាជាមនុស្សស្និទ្ធស្នាលបានទៀត។",
    "ខ្ញុំមិនសោកស្តាយដែលបានស្រឡាញ់អ្នកទេ តែសោកស្តាយដែលស្រឡាញ់មនុស្សម្នាក់ដែលមិនអាចជ្រើសរើសខ្ញុំ។",
    "មនុស្សដែលយើងនឹកបំផុត ពេលខ្លះគឺជាមនុស្សដែលយើងមិនអាចផ្ញើសារទៅរកបានទៀត។",
    "ខ្ញុំធ្វើដូចជាមិនអី ព្រោះមិនចង់ឱ្យអ្នកដឹងថាការបាត់បង់អ្នកធ្វើឱ្យខ្ញុំឈឺប៉ុណ្ណា។",
    "បើការស្រឡាញ់អាចបង្ខំចិត្តមនុស្សបាន ខ្ញុំប្រហែលមិនចាំបាច់ឈឺចាប់ដល់ថ្នាក់នេះទេ។",
    "ខ្ញុំមានពាក្យជាច្រើនចង់ប្រាប់អ្នក តែចុងក្រោយបានត្រឹមតែលាក់ទុកក្នុងចិត្ត។",
    "ពេលខ្លះ យើងគ្រាន់តែជាមនុស្សម្នាក់ក្នុងជីវិតគេ ប៉ុន្តែគេបែរជាជីវិតទាំងមូលរបស់យើង។",
    "ពេលខ្លះ ការស្ងាត់មិនមែនមិនមានអ្វីនិយាយទេ តែគ្មានអ្នកណាចង់ស្ដាប់។",
    "អ្វីដែលឈឺបំផុត គឺការខំធ្វើជាមិនអី ទាំងក្នុងចិត្តបែកបាក់អស់ហើយ។",
    "ខ្ញុំធ្លាប់គិតថាយើងនឹងទៅដល់ថ្ងៃចុងក្រោយ តែចុងក្រោយយើងសូម្បីតែថ្ងៃស្អែកក៏គ្មាន។",
    "មនុស្សដែលធ្លាប់ធ្វើឱ្យខ្ញុំញញឹម គឺជាមនុស្សដែលធ្វើឱ្យខ្ញុំយំច្រើនជាងគេ។",
    "ខ្ញុំមិនសុំឱ្យអ្នកត្រឡប់មកវិញទេ គ្រាន់តែសុំកុំធ្វើដូចជាយើងមិនធ្លាប់ស្គាល់គ្នា។",
    "ការរង់ចាំមនុស្សដែលមិនមានបំណងត្រឡប់មក គឺជាការឈឺចាប់ដែលគ្មានថ្ងៃកំណត់។",
    "បើការស្រឡាញ់មិនអាចធ្វើឱ្យអ្នកនៅបាន យ៉ាងហោចណាស់ការចាកចេញរបស់អ្នក កុំធ្វើឱ្យខ្ញុំស្អប់ខ្លួនឯង។",
    "ពេលអ្នកលែងស្រឡាញ់ សូមប្រាប់ត្រង់ៗ កុំទុកឱ្យខ្ញុំស្រឡាញ់អ្នកតែម្នាក់ឯង។",
    "ខ្ញុំលួចស្រឡាញ់គេរាល់ថ្ងៃ តែគេមិនដែលដឹងថាមានមនុស្សម្នាក់កំពុងនឹកគេឡើយ។",
    "ខ្ញុំចង់ប្រាប់ថាស្រឡាញ់ តែខ្លាចសូម្បីតែភាពស្និទ្ធស្នាលក៏ត្រូវបាត់បង់។",
    "ខ្ញុំមានសិទ្ធិត្រឹមតែមើលគេពីចម្ងាយ តែគេមានសិទ្ធិស្រឡាញ់អ្នកណាក៏បាន។",
    "ខ្ញុំលួចញញឹមពេលឃើញគេ តែគេញញឹមព្រោះមានអ្នកផ្សេង។",
    "រាល់ពេលគេបង្ហោះរូបជាមួយអ្នកណាម្នាក់ ខ្ញុំតែងតែញញឹមទាំងចិត្តឈឺ។",
    "ខ្ញុំចាំសារពីគេរាល់ថ្ងៃ តែគេមិនដឹងថាខ្ញុំកំពុងរង់ចាំ។",
    "ខ្ញុំចង់ក្លាយជាមនុស្សក្នុងបេះដូងគេ តែចុងក្រោយបានត្រឹមជាមនុស្សម្នាក់ក្នុងបញ្ជីមិត្តភក្តិ។",
    "ខ្ញុំស្គាល់គ្រប់យ៉ាងអំពីគេ តែគេប្រហែលមិនស្គាល់សូម្បីតែអារម្មណ៍ខ្ញុំ។",
    "ខ្ញុំលួចស្រឡាញ់គេដោយគ្មានលក្ខខណ្ឌ តែគេលួចមានចិត្តឱ្យអ្នកផ្សេងដោយគ្មានខ្ញុំដឹង។",
    "គេជាមនុស្សដែលខ្ញុំចង់បានបំផុត តែខ្ញុំជាមនុស្សដែលគេមិនធ្លាប់គិតចង់បាន។",
    "ខ្ញុំមិនហ៊ានសារភាព ព្រោះខ្លាចចម្លើយរបស់គេធ្វើឱ្យខ្ញុំបាត់បង់សូម្បីតែក្តីសង្ឃឹម។",
    "អ្វីដែលឈឺបំផុត គឺការស្រឡាញ់មនុស្សម្នាក់ដែលយើងមិនអាចប្រាប់ថាយើងស្រឡាញ់គេប៉ុណ្ណា។",
    "ខ្ញុំស្រឡាញ់អ្នកក្នុងភាពស្ងៀមស្ងាត់ ទោះដឹងថាអ្នកមិនដែលមើលឃើញខ្ញុំក៏ដោយ។",
    "ខ្ញុំមិនមែនមិនចង់ទៅទេ តែខ្ញុំនៅតែសង្ឃឹមថាអ្នកនឹងហៅឱ្យខ្ញុំនៅ។",
    "មនុស្សដែលខ្ញុំចង់បានបំផុត បែរជាជាមនុស្សដែលខ្ញុំមិនអាចមាន។",
    "ខ្ញុំចង់បានក្តីស្រឡាញ់ពីអ្នក តែមិនចង់បានការអាណិតពីអ្នកទេ។",
    "បេះដូងខ្ញុំមានតែអ្នក តែបេះដូងអ្នកមានកន្លែងសម្រាប់មនុស្សផ្សេង។",
    "ខ្ញុំមិនដែលធុញនឹងអ្នកទេ តែប្រហែលអ្នកធុញនឹងវត្តមានរបស់ខ្ញុំហើយ។",
    "ពេលអ្នកនិយាយពីគេ ខ្ញុំត្រូវធ្វើពុតថាសប្បាយចិត្ត ទាំងដែលក្នុងចិត្តកំពុងឈឺ។",
    "ខ្ញុំចង់ក្លាយជាមនុស្សដែលអ្នកនឹក មិនមែនជាមនុស្សដែលអ្នកភ្លេច។",
    "ការលួចស្រឡាញ់គេ គឺស្រឡាញ់ដោយគ្មានសិទ្ធិទាមទារអ្វីពីគេ។",
    "ខ្ញុំមិនខឹងដែលអ្នកជ្រើសរើសគេទេ តែខ្ញុំឈឺចាប់ដែលមិនមែនជាខ្ញុំ។",
    "បើថ្ងៃណាមួយអ្នកនឹកខ្ញុំ សូមចាំថាខ្ញុំធ្លាប់រង់ចាំអ្នកយ៉ាងយូរ។",
    "ខ្ញុំចង់សួរថា អ្នកធ្លាប់មានអារម្មណ៍ដូចខ្ញុំខ្លះទេ?",
    "មិនមែនគ្រប់ការរង់ចាំសុទ្ធតែទទួលបានការត្រឡប់មកវិញទេ។",
    "ខ្ញុំអាចទទួលយកការពិតបាន តែពិបាកទទួលយកថាខ្ញុំមិនមែនជាមនុស្សដែលអ្នកស្រឡាញ់។",
    "អ្នកប្រហែលជាភ្លេចអ្វីៗទាំងអស់ហើយ តែខ្ញុំនៅតែចាំសូម្បីតែពាក្យតូចៗរបស់អ្នក។",
    "ខ្ញុំមិនចង់រំខានជីវិតអ្នកទេ គ្រាន់តែចង់នៅក្នុងការចងចាំរបស់អ្នកបន្តិចក៏បាន។",
    "ពេលខ្លះ ការស្រឡាញ់មនុស្សខុស មិនមែនជាកំហុសរបស់បេះដូងទេ តែជាមេរៀនមួយនៃជីវិត។",
    "ខ្ញុំញញឹមពេលឃើញអ្នកមានសុភមង្គល ទោះមនុស្សដែលធ្វើឱ្យអ្នកញញឹមមិនមែនជាខ្ញុំក៏ដោយ។",
    "អ្វីដែលឈឺជាងការបាត់បង់ គឺការដឹងថាយើងមិនដែលមានគេតាំងពីដំបូង។",
    "ខ្ញុំសុខចិត្តធ្វើជាមនុស្សស្ងាត់ម្នាក់ក្នុងជីវិតអ្នក ប្រសើរជាងមិនបានស្គាល់អ្នកសោះ។"
    ]

FUN_EMOJIS = ["😂", "🤣", "😜", "🤪", "😹", "🙃", "💀", "🎭", "🌀", "✨", "💫", "🔥"]

def get_random_emoji():
    return random.choice(FUN_EMOJIS)

# ==================== ប្រវត្តិចម្លើយ !nh ====================
nh_history = [10]
NH_MAX_HISTORY = 30

def get_random_nh_answer():
    global nh_history
    available_answers = [a for a in RANDOM_ANSWERS if a not in nh_history]
    if not available_answers:
        nh_history = []
        available_answers = RANDOM_ANSWERS.copy()
    selected = random.choice(available_answers)
    nh_history.append(selected)
    if len(nh_history) > NH_MAX_HISTORY:
        nh_history.pop(0)
    return selected

# ==================== ពាក្យ random សម្រាប់ !me (ដាច់ដោយឡែកពី !nh) ====================
ME_ANSWERS = [
    "អ្នកគឺជាមនុស្សសាវ៉ា",
    "អ្នកគឺជាមនុស្សសាវ៉ា",
    "អ្នកគឺជាមនុស្សសាវ៉ា",
    "អ្នកគឺជាមនុស្សសាវ៉ា",
    "អ្នកគឺជាមនុស្សសាវ៉ា",
    "អ្នកគឺជាមនុស្សជោរ",
    "អ្នកគឺជាមនុស្សជោរ",
    "អ្នកគឺជាមនុស្សជោរ",
    "អ្នកគឺជាមនុស្សជោរ",
    "អ្នកគឺជាមនុស្សជោរ",
    "អ្នកគឺជាមនុស្សស្មោះ",
    "អ្នកគឺជាមនុស្សកម្រ",
    "អ្នកគឺជាមនុស្សពិសេស",
    "អ្នកគឺជាមនុស្សល្ងង់",
    "អ្នកគឺជាមនុស្សឆ្គួត",
    "អ្នកគឺជាមនុស្សព្រីហ្វាយ",
    "អ្នកគឺជាមនុស្សខូច",
    "អ្នកគឺជាមនុស្សអន់",
    "អ្នកគឺជាមនុស្សពូកែ",
    "អ្នកគឺជាមនុស្សចិត្តល្អ",
    "អ្នកគឺជាមនុស្សទន់ខ្សោយ",
    "អ្នកគឺជាមនុស្សកាក",
    "អ្នកគឺជាមនុស្សកាក",
    "អ្នកគឺជាមនុស្សពូកែអួត",
    "អ្នកគឺជាមនុស្សលេងសើច",
    "អ្នកគឺជាមនុស្សរករឿង",
    "អ្នកគឺជាមនុស្សដែលគេទុកចោល",
    "អ្នកគឺជាមនុស្សនិយាយច្រើន",
    "អ្នកគឺជាមនុស្សគ្មានន័យ",
    "អ្នកគឺជាមនុស្សគួរឲ្យស្រលាញ់",
    "អ្នកគឺជាមនុស្សគួរឲ្យខ្លាច",
    "អ្នកគឺជាមនុស្សគួរឲ្យអស់សំណើច",
    "អ្នកគឺជាមនុស្សគួរឲ្យធុញ",
    "អ្នកគឺជាមនុស្សគួរឲ្យច្រណែន",
    "អ្នកគឺជាមនុស្សគួរឲ្យអាណិត"
    "អ្នកគឺជាមនុស្សខ្ជិល",
]

me_history = [20]
ME_MAX_HISTORY = 20  # តូចជាង !nh ដើម្បីកុំឲ្យចេញច្រើនពេក

def get_random_me_answer():
    global me_history
    available_answers = [a for a in ME_ANSWERS if a not in me_history]
    if not available_answers:
        me_history = []
        available_answers = ME_ANSWERS.copy()
    selected = random.choice(available_answers)
    me_history.append(selected)
    if len(me_history) > ME_MAX_HISTORY:
        me_history.pop(0)
    return selected

# ==================== បញ្ជីសំណួរ !ha ====================
HA_QUESTIONS = [
    {"question": "តើអ្នកគឺជាមនុស្សមែនទេ?", "yes_response": "អ្នកពិតជាមនុស្សមែន! សួស្ដីមនុស្ស😊", "no_response": "អូ! បើមិនមែនមនុស្ស តើអ្នកជាសត្វអ្វី? 👽"},
    {"question": "តើអ្នកចូលចិត្តញ៉ាំបាយទេ?", "yes_response": "អស្ចារ្យ! ញ៉ាំបាយឲ្យបានច្រើនណា ឆាប់ធំ! 🍚", "no_response": "អូ! ចុះអ្នកចូលចិត្តញ៉ាំអីវិញ? 🍜"},
    {"question": "តើអ្នកចូលចិត្តឆ្មាទេ?", "yes_response": "មីវៗ! ឆ្មាក៏ស្រលាញ់អ្នកដែរ! 🐱", "no_response": "អូ! ចុះអ្នកចូលចិត្តសត្វអីវិញ? 🐶"},
    {"question": "តើអ្នកចូលចិត្តរាំទេ?", "yes_response": "វ៉ោវ! រាំឲ្យសប្បាយណា! 💃", "no_response": "អូ! ចុះអ្នកចូលចិត្តធ្វើអីវិញ? 🎵"},
    {"question": "តើអ្នកគិតថាអ្នកបានធ្វើល្អគ្រប់គ្រាន់ហើយឬ?", "yes_response": "ធ្វើប៉ុណ្ណឹងហើយហៅថាល្អ? កុំមកអួតអាង", "no_response": "ដឹងខ្លួនឯងផង ទើបដឹងថាខ្លួនឯងអន់ប៉ុណ្ណា"},
    {"question": "តើអ្នកគិតថាគេគួរតែអរគុណអ្នកមែនទេ?", "yes_response": "អរគុណអី? កុំធ្វើជាអ្នកល្អពេក", "no_response": "ល្អហើយដែលដឹង ព្រោះអ្វីដែលអ្នកធ្វើទៅ គ្មានតម្លៃសម្រាប់គេសោះ"},
    {"question": "តើអ្នកជាមនុស្សស្មោះមែនទេ?", "yes_response": "កុំមកថាខ្លួនឯងស្មោះអី មនុស្សសាវ៉ា", "no_response": "អ្នកគឺជាមនុស្សសាវ៉ាដែលទទួលស្គាល់ខ្លួនឯងសាវ៉ា"},
    {"question": "ឧទាហរណ៍ថា៖ អ្នករើសបានដុំមាស ១០ គីឡូក្រាម តើអ្នកសប្បាយចិត្តទេ?", "yes_response": "ឈប់គិតទៅ វាគ្រាន់តែជាឧទាហរណ៍ប៉ុណ្ណោះ", "no_response": "ហេតុអ្វី?"},
]

ha_question_history = []
HA_MAX_HISTORY = 30

def get_random_ha_question():
    global ha_question_history
    available_questions = [q for q in HA_QUESTIONS if q not in ha_question_history]
    if not available_questions:
        ha_question_history = []
        available_questions = HA_QUESTIONS.copy()
    selected = random.choice(available_questions)
    ha_question_history.append(selected)
    if len(ha_question_history) > HA_MAX_HISTORY:
        ha_question_history.pop(0)
    return selected

# ==================== Button View (!ha) ====================
class HaView(View):
    def __init__(self, question_data, author_id):
        super().__init__(timeout=60)
        self.question_data = question_data
        self.author_id = author_id
        self.message = None

    @discord.ui.button(label="បាទ/ចាស", style=discord.ButtonStyle.success, emoji="✅")
    async def yes_button(self, interaction: discord.Interaction, button: Button):
        if interaction.user.id != self.author_id:
            await interaction.response.send_message("❌ សំណួរនេះសម្រាប់តែអ្នកដែលបានប្រើ !ha ប៉ុណ្ណោះ!", ephemeral=True)
            return
        await interaction.response.send_message(f"{interaction.user.mention} {self.question_data['yes_response']}")
        for child in self.children:
            child.disabled = True
        await interaction.message.edit(view=self)

    @discord.ui.button(label="ទេ", style=discord.ButtonStyle.danger, emoji="❌")
    async def no_button(self, interaction: discord.Interaction, button: Button):
        if interaction.user.id != self.author_id:
            await interaction.response.send_message("❌ សំណួរនេះសម្រាប់តែអ្នកដែលបានប្រើ !ha ប៉ុណ្ណោះ!", ephemeral=True)
            return
        await interaction.response.send_message(f"{interaction.user.mention} {self.question_data['no_response']}")
        for child in self.children:
            child.disabled = True
        await interaction.message.edit(view=self)

    async def on_timeout(self):
        for child in self.children:
            child.disabled = True
        if self.message:
            await self.message.edit(view=self)

# ==================== Mention Reply ====================
# កែពី set ទៅជា dict ដើម្បីកុំឲ្យ error ពេល .get()
mention_reply_history = {}
MENTION_MAX_HISTORY = 20  # កម្រិតតូច ដូច !jo ដែរ

def get_random_mention_reply(user_id):
    funny_replies = [
        f"បងស្រឡាញ់អូននិងកូន {get_random_emoji()}",
        f"បង Team CG ចុះប្អូន? {get_random_emoji()}",
        f"កុំនិយាយច្រើនពេក ទៅដេកទៅ {get_random_emoji()}",
        f"និយាយច្រើនម៉េស!! {get_random_emoji()}",
        f"ជោរម៉េសអូន! {get_random_emoji()}",
        f"ផឹកទឹកឲ្យបានច្រើនណា {get_random_emoji()}",
        f"ញ៉ាំបាយឲ្យបានច្រើនណា ឆាប់ធំ {get_random_emoji()}",
        f"បាទបងបាទ {get_random_emoji()}",
        f"លុបចោលទៅ ខ្ញុំខ្លាច {get_random_emoji()}",
        f"ស្អីជាតម្លៃ? {get_random_emoji()}",
        f"អរគុណ តែខ្ញុំមិនបានសុំមតិទេ {get_random_emoji()}",
        f"អ្នកនិយាយច្រើន តែគ្មានន័យទេ {get_random_emoji()}",
        f"ក្មួយ... ពូអរគុណក្មួយ ដែលក្មួយមិនប្រកាន់វ័យពូ {get_random_emoji()}",
        f"ចប់ត្រឹមនេះ។ ខ្ញុំមិនចង់និយាយជាមួយមនុស្សកាកៗទេ {get_random_emoji()}",
        f"ខ្ញុំគ្មានពេលទេ {get_random_emoji()}",
        f"ក្មេងជោរ {get_random_emoji()}",
        f"ក្មេងជោរ {get_random_emoji()}",
        f"ខូចក្មេងមួយទទេរ {get_random_emoji()}",
        f"ហែងណាគេ? {get_random_emoji()}",
        f"ឆាប់ទះមាត់ខ្លួនឯងភ្លាម {get_random_emoji()}",
        f"អរគុណច្រើន {get_random_emoji()}",
        f"ភ្ញាក់ខ្លួនឡើងប្អូន {get_random_emoji()}",
        f"គេថាគេហ្នឹងហា {get_random_emoji()}",
        f"អេ!! ក្មេងជោរ {get_random_emoji()}",
        f"ខំម៉េស!! គិតថាគេមកវិញមែន? {get_random_emoji()}",
        f"ប៉ុណ្ណឹងបានហើយ ខ្ញុំខ្លាចណាស់ {get_random_emoji()}",
        f"JKJ {get_random_emoji()}",
        f"ស្រឡាញ់ម៉េស {get_random_emoji()}",
        f"You are my type {get_random_emoji()}",
        f"បើញុមវិញខ្មាស់គេងាប់ {get_random_emoji()}",
        f"សុំទោស {get_random_emoji()}",
        f"ក្មេងកាក {get_random_emoji()}",
    ]
    last_reply = mention_reply_history.get(user_id)
    available_replies = [r for r in funny_replies if r != last_reply]
    if not available_replies:
        available_replies = funny_replies.copy()
    selected = random.choice(available_replies)
    # កម្រិតប្រវត្តិតូច ដូច !jo
    if len(mention_reply_history) >= MENTION_MAX_HISTORY:
        oldest_key = next(iter(mention_reply_history))
        del mention_reply_history[oldest_key]
    mention_reply_history[user_id] = selected
    return selected

# ==================== !ku (ទាយគូរ random) ====================
KU_AGES = list(range(18, 41))  # អាយុ 18-40
KU_GENDERS = ["ប្រុស 👦", "ស្រី 👧"]
KU_HEIGHTS = [
    "140 cm", "145 cm", "150 cm", "155 cm", "160 cm", "165 cm", "170 cm",
    "175 cm", "180 cm", "185 cm", "190 cm", "195 cm", "200 cm", "205 cm",
]
KU_JOBS = [
    "គ្រូបង្រៀន 📚", "វេជ្ជបណ្ឌិត 🩺", "អ្នកគិតលុយ 🏦",
    "អ្នកលក់ 🛍️", "អ្នកចម្អិនម្ហូប 👨‍🍳", "អ្នកសារព័ត៌មាន 📰",
    "អ្នកថតរូប 📷", "អ្នករចនា 🎨", "អ្នកសរសេរកូដ 💻",
    "អ្នកលេងហ្គេម 🎮", "អ្នកច្រៀង 🎤", "អ្នករាំ 💃",
    "អ្នកអភិវឌ្ឍន៍ 📱", "អ្នកជំនួញ 💼", "អ្នកគ្រប់គ្រង 🧑‍💼",
    "អ្នកបកប្រែ 🌐", "អ្នកថែទាំ 🩹", "អ្នកដឹកជញ្ជូន 🚚",
    "អ្នកកាត់សក់ ✂️", "អ្នកថតវីដេអូ 🎥",
]
KU_HOBBIES = [
    "អានសៀវភៅ 📖", "លេងហ្គេម 🎮", "មើលភាពយន្ត 🎬",
    "ច្រៀង 🎤", "រាំ 💃", "ដើរលេង 🚶", "ធ្វើម្ហូប 🍳",
    "ថតរូប 📷", "គូររូប 🎨", "ហាត់ប្រាណ 🏋️",
    "ហែលទឹក 🏊", "ជិះកង់ 🚴", "អានម៉ង់ហ្គា 📚",
    "មើលសត្វ 🐾", "ដាំដើមឈើ 🌱", "ស្តាប់តន្ត្រី 🎧",
    "លេងកីឡា ⚽", "ទិញឥវ៉ាន់ 🛒", "រៀនភាសាថ្មី 🗣️",
]

KU_EMOJIS = ["💘", "💖", "💕", "💞", "💓", "💗", "❤️", "🩷"]
KU_COLORS = [0xFF6B6B, 0x4ECDC4, 0x45B7D1, 0x96CEB4, 0xFFEAA7, 0x9B59B6, 0x3498DB, 0xFF1493]

# ==================== Role ID សម្រាប់ពិនិត្យភេទ ====================
FEMALE_ROLE_ID = 1496042001450401812  # ← ដាក់ Role ID "female" ពិតរបស់អ្នក
MALE_ROLE_ID   = 987654321098765432  # ← ដាក់ Role ID "male" ពិតរបស់អ្នក (បើមាន)
# ==================================================================

# ប្រវត្តិ !ku ដើម្បីកុំឲ្យចេញដដែលៗ
ku_history = [5]
KU_MAX_HISTORY = 15


def get_random_ku(target_gender=None):
    """
    target_gender: "ប្រុស 👦" ឬ "ស្រី 👧" ឬ None
    - បើ target ជាស្រី → គូរជាប្រុស
    - បើ target ជាប្រុស → គូរជាស្រី
    """
    global ku_history

    # កំណត់ភេទគូរ (ផ្ទុយពីភេទអ្នកប្រើ)
    if target_gender == "ស្រី 👧":
        partner_gender = "ប្រុស 👦"
    elif target_gender == "ប្រុស 👦":
        partner_gender = "ស្រី 👧"
    else:
        partner_gender = random.choice(KU_GENDERS)

    partner = {
        "age": random.choice(KU_AGES),
        "gender": partner_gender,
        "height": random.choice(KU_HEIGHTS),
        "job": random.choice(KU_JOBS),
        "hobby": random.choice(KU_HOBBIES),
    }

    # ពិនិត្យថាមិនដូចប្រវត្តិ
    key = f"{partner['age']}-{partner['gender']}-{partner['height']}-{partner['job']}-{partner['hobby']}"
    if key in ku_history:
        for _ in range(5):
            partner = {
                "age": random.choice(KU_AGES),
                "gender": partner_gender,
                "height": random.choice(KU_HEIGHTS),
                "job": random.choice(KU_JOBS),
                "hobby": random.choice(KU_HOBBIES),
            }
            key = f"{partner['age']}-{partner['gender']}-{partner['height']}-{partner['job']}-{partner['hobby']}"
            if key not in ku_history:
                break

    ku_history.append(key)
    if len(ku_history) > KU_MAX_HISTORY:
        ku_history.pop(0)
    return partner
# ==================== Events ====================
@bot.event
async def on_ready():
    await bot.change_presence(activity=discord.Game(name="!nh | !me | !ha | !ran | !luv | !jo | !vai | !me​ | !ku"))
    print(f"✅ Bot Online: {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if bot.user in message.mentions:
        reply = get_random_mention_reply(message.author.id)
        await message.channel.send(f"{message.author.mention} {reply}")
    await bot.process_commands(message)

# ==================== !nh (សង្ខេប) ====================
@bot.command()
async def nh(ctx, *, target: discord.Member = None):
    if target is None:
        target = ctx.author

    answer = get_random_nh_answer()
    colors = [0xFF6B6B, 0x4ECDC4, 0x45B7D1, 0x96CEB4, 0xFFEAA7, 0x9B59B6, 0x3498DB]
    color = random.choice(colors)

    embed = discord.Embed(description=answer, color=color)
    embed.set_author(
        name=target.display_name,
        icon_url=target.avatar.url if target.avatar else None
    )
    await ctx.send(embed=embed)

# ==================== !me (ចេញពាក្យ random ដូច !nh) ====================
@bot.command()
async def me(ctx, *, target: discord.Member = None):
    if target is None:
        target = ctx.author

    answer = get_random_me_answer()
    colors = [0xFF6B6B, 0x4ECDC4, 0x45B7D1, 0x96CEB4, 0xFFEAA7, 0x9B59B6, 0x3498DB]
    color = random.choice(colors)

    embed = discord.Embed(description=answer, color=color)
    embed.set_author(
        name=target.display_name,
        icon_url=target.avatar.url if target.avatar else None
    )
    await ctx.send(embed=embed)

# ==================== !luv (អក្សរខាងលើ + GIF ខាងក្រោម ក្នុងសារតែមួយ) ====================
# ==================== !luv (GIF តាមកម្រិត) ====================
@bot.command()
async def luv(ctx, name1: discord.Member, name2: discord.Member):
    love_percent = random.randint(0, 100)

    # ✅ កំណត់កម្រិត + ជ្រើសរើស GIF តាមកម្រិត
    if love_percent >= 90:
        color, status, emoji = 0xFF1493, "ស្នេហ៍ខ្លាំងណាស់! 💘", "💖"
        gif_list = LUV_GIFS_90
    elif love_percent >= 70:
        color, status, emoji = 0xE91E63, "ស្នេហ៍ច្រើនណាស់! 😍", "💕"
        gif_list = LUV_GIFS_70
    elif love_percent >= 50:
        color, status, emoji = 0x9C27B0, "ស្នេហាកំពុងលូតលាស់! 💗", "💞"
        gif_list = LUV_GIFS_50
    elif love_percent >= 30:
        color, status, emoji = 0x607D8B, "នៅមានឱកាស... 💭", "💔"
        gif_list = LUV_GIFS_30
    else:
        color, status, emoji = 0x3F51B5, "រកស្នេហ៍ថ្មីទៅ! 😿", "🥀"
        gif_list = LUV_GIFS_0

    # Progress bar 10 blocks
    filled = int(love_percent / 10)
    bar = "🩷" * filled + "⬛" * (10 - filled)

    # ជ្រើសរើស GIF ចៃដន្យពីកម្រិតនោះ
    gif = random.choice(gif_list) if gif_list else None

    # ✅ អក្សរខាងលើ + GIF ខាងក្រោម ក្នុងសារតែមួយ
    embed = discord.Embed(
        title="💘 តេស្ដស្នេហា",
        description=(
            f"**{name1.display_name}** 💞 **{name2.display_name}**\n\n"
            f"{emoji} **{love_percent}%**\n"
            f"`{bar}`\n\n"
            f"**{status}**"
        ),
        color=color
    )

    if gif:
        embed.set_image(url=gif)

    embed.set_footer(
        text=f"Test requested by {ctx.author.display_name} • Just for fun",
        icon_url=ctx.author.display_avatar.url if ctx.author.display_avatar else None
    )

    await ctx.send(embed=embed)
    
# ==================== !ran (Honesty Test — កម្រិតដូច !jo) ====================
@bot.command()
async def ran(ctx, *, target: discord.Member = None):
    if target is None:
        target = ctx.author

    honest = random.randint(0, 100)
    savage = 100 - honest

    # កំណត់កម្រិតដូច !jo (5 កម្រិត)
    if honest >= 90:
        color = 0x2ECC71
        label = "😇 ស្មោះខ្លាំងណាស់!"
        emoji = "🌟"
    elif honest >= 70:
        color = 0x4ECDC4
        label = "✨ ស្មោះល្អ"
        emoji = "😎"
    elif honest >= 50:
        color = 0xFFEAA7
        label = "🙂 ស្មោះមធ្យម"
        emoji = "👌"
    elif honest >= 30:
        color = 0xFF9F43
        label = "😅 ស្មោះតិច"
        emoji = "😬"
    else:
        color = 0xE74C3C
        label = "🔥 សាវ៉ាខ្លាំង!"
        emoji = "💀"

    # Progress bars 10 blocks (ដូច !jo)
    bar_length = 10
    honest_filled = int(honest / 10)
    savage_filled = int(savage / 10)
    honest_bar = "🟩" * honest_filled + "⬛" * (bar_length - honest_filled)
    savage_bar = "🟥" * savage_filled + "⬛" * (bar_length - savage_filled)

    embed = discord.Embed(
        title=f"{emoji} តេស្តភាពស្មោះ",
        description=f"{target.mention}",
        color=color
    )
    embed.add_field(name="😇 ភាពស្មោះ", value=f"**{honest}%**\n`{honest_bar}`", inline=False)
    embed.add_field(name="🔥 ភាពសាវ៉ា", value=f"**{savage}%**\n`{savage_bar}`", inline=False)
    embed.add_field(name="💬 ស្ថានភាព", value=label, inline=False)

    if target.display_avatar:
        embed.set_thumbnail(url=target.display_avatar.url)

    embed.set_footer(text=f"Test requested by {ctx.author.display_name} • Just for fun")
    await ctx.send(embed=embed)

# ==================== !ha ====================
@bot.command()
async def ha(ctx):
    q = get_random_ha_question()

    embed = discord.Embed(
        description=f"❓ {q['question']}",
        color=discord.Color.blue()
    )

    view = HaView(q, ctx.author.id)
    message = await ctx.send(embed=embed, view=view)
    view.message = message

# ==================== !jo (តេស្តភាពជោរ) ====================
@bot.command()
async def jo(ctx, *, target: discord.Member = None):
    """តេស្តភាពជោរ — បើមិន mention នឹងតេស្តខ្លួនឯង"""
    if target is None:
        target = ctx.author

    luck = random.randint(0, 100)

    # កំណត់កម្រិតភាពជោរ
    if luck >= 90:
        color = 0xFFD700
        label = "🍀 ជោរខ្លាំងណាស់!"
        emoji = "🌟"
    elif luck >= 70:
        color = 0x4ECDC4
        label = "✨ ជោរល្អ"
        emoji = "😎"
    elif luck >= 50:
        color = 0xFFEAA7
        label = "🙂 ជោរមធ្យម"
        emoji = "👌"
    elif luck >= 30:
        color = 0xFF9F43
        label = "😅 ជោរតិច"
        emoji = "😬"
    else:
        color = 0xFF6B6B
        label = "💀 ជោរអន់ខ្លាំង!"
        emoji = "😭"

    # បង្កើត Progress Bar
    bar_length = 10
    filled = int(luck / 10)
    bar = "🟩" * filled + "⬛" * (bar_length - filled)

    embed = discord.Embed(
        title=f"{emoji} តេស្តភាពជោរ",
        description=f"{target.mention}",
        color=color
    )
    embed.add_field(name="🍀 ភាគរយជោរ", value=f"**{luck}%**", inline=True)
    embed.add_field(name="📊 កម្រិត", value=bar, inline=False)
    embed.add_field(name="💬 ស្ថានភាព", value=label, inline=False)

    if target.avatar:
        embed.set_thumbnail(url=target.avatar.url)

    await ctx.send(embed=embed)

# ==================== !vai (ចៃដន្យ GIF) ====================
@bot.command()
async def vai(ctx, *, target: discord.Member = None):
    if target is None:
        embed = discord.Embed(
            title="⚠️ ត្រូវការ Mention",
            description="សូម Mention អ្នកណាម្នាក់!\n\n**ឧទាហរណ៍:** `!vai @user`",
            color=0xFF6B6B
        )
        await ctx.send(embed=embed)
        return

    if not VAI_GIFS:
        await ctx.send("❌ មិនទាន់មាន GIF ទេ!")
        return

    gif = random.choice(VAI_GIFS)

    # បង្កើត Embed ឲ្យដូចរូបភាព
    embed = discord.Embed(
        description=f"{ctx.author.mention} បានវាយ {target.mention} 🥰", # អាចកែពាក្យតាមចិត្ត
        color=0x2F3136  # ពណ៌ប្រផេះងងឹត (ដូចរូបភាព)
    )
    embed.set_image(url=gif)
    
    # ដាក់ Footer ជាឈ្មោះ Bot (ដូចរូបភាពមាន ZeroTwo.bot)
    embed.set_footer(
        text=bot.user.name, 
        icon_url=bot.user.display_avatar.url
    )

    await ctx.send(embed=embed)

# ==================== !ku (Command) ====================
@bot.command()
async def ku(ctx, *, target: discord.Member = None):
    """ទាយគូររបស់អ្នកដោយ random (ប្រុសចូលស្រី ស្រីចូលប្រុស)"""
    if target is None:
        target = ctx.author

    # ✅ ពិនិត្យ Role ID
    has_female = any(role.id == FEMALE_ROLE_ID for role in target.roles)
    has_male   = any(role.id == MALE_ROLE_ID   for role in target.roles)

    if has_female:
        target_gender = "ស្រី 👧"
    elif has_male:
        target_gender = "ប្រុស 👦"
    else:
        # គ្មាន role ទាំងពីរ → ចៃដន្យ
        target_gender = random.choice(["ប្រុស 👦", "ស្រី 👧"])

    partner = get_random_ku(target_gender)
    emoji = random.choice(KU_EMOJIS)
    color = random.choice(KU_COLORS)

    embed = discord.Embed(
        title=f"{emoji} គូរព្រេងរបស់អ្នក",
        description=f"លទ្ធផលសម្រាប់ {target.mention}",
        color=color
    )
    embed.add_field(name="🎂 អាយុ", value=f"**{partner['age']} ឆ្នាំ**", inline=True)
    embed.add_field(name="🚻 ភេទ", value=f"**{partner['gender']}**", inline=True)
    embed.add_field(name="📏 កម្ពស់", value=f"**{partner['height']}**", inline=True)
    embed.add_field(name="💼 មុខរបរ", value=f"**{partner['job']}**", inline=False)
    embed.add_field(name="🎯 ចំណូលចិត្ត", value=f"**{partner['hobby']}**", inline=False)

    if target.display_avatar:
        embed.set_thumbnail(url=target.display_avatar.url)

    embed.set_footer(text=f"ទាយដោយ {ctx.author.display_name} • Just for fun 💘")
    await ctx.send(embed=embed)
       
@bot.command()
async def sad(ctx, *, target: discord.Member = None):
    """តេស្តភាពសោកសៅ — បើមិន mention នឹងតេស្តខ្លួនឯង"""
    if target is None:
        target = ctx.author

    sad_percent = random.randint(0, 100)
    gif = get_random_sad_gif(sad_percent)  # បញ្ជូនភាគរយទៅ function

    # កំណត់ពណ៌ និងពាក្យបញ្ជាក់ តាមភាគរយ
    if sad_percent >= 70:
        color = 0x34495E
        sad_text = "😭 sad ខ្លាំងៗ ដាច់ខ្យល់ឥឡូវហើយ!"
    elif sad_percent >= 40:
        color = 0x85929E
        sad_text = "😔 sad មធ្យម អត់ដល់ថ្នាក់ស្លាប់ទេ"
    else:
        color = 0xD5D8DC
        sad_text = "😌 ជីវិត Chill Chill ខ្ពើម Sad!"

    embed = discord.Embed(
        title="😢 តេស្តភាពសោកសៅ",
        description=(
            f"{target.mention} អ្នក sad **{sad_percent}%**\n"
            f"**{sad_text}**"
        ),
        color=color
    )
    embed.set_image(url=gif)

    if target.display_avatar:
        embed.set_thumbnail(url=target.display_avatar.url)

    embed.set_footer(
        text=f"Test requested by {ctx.author.display_name} • Just for fun",
        icon_url=ctx.author.display_avatar.url if ctx.author.display_avatar else None
    )
    await ctx.send(embed=embed)
     
# ==================== Start Bot ====================
if __name__ == "__main__":
    if not DISCORD_TOKEN or DISCORD_TOKEN == "PASTE_YOUR_NEW_BOT_TOKEN_HERE":
        print("❌ សូមដាក់ DISCORD_TOKEN ក្នុង main.py")
    else:
        print("🚀 Bot is starting...")
        bot.run(DISCORD_TOKEN)