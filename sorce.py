import telethon 
import asyncio
import random
from datetime import datetime
from telethon import TelegramClient
from telethon import events
from telethon.tl.functions.contacts import BlockRequest,UnblockRequest
from telethon.tl.types import MessageEntityMention
from telethon.tl.types import MessageMediaDocument
from telethon.tl.types import DocumentAttributeSticker
from telethon.tl.types import MessageMediaPhoto
from telethon.tl.types import PeerUser
from telethon.tl.functions.channels import EditTitleRequest
from telethon.tl.functions.account import UpdateProfileRequest
file=[
        'ما هو أكثر شيء تحبينه في علاقتنا؟',
        "كيف تعرفتِ على الحب لأول مرة؟ وهل تغير مفهومك له مع مرور الوقت؟"
        "هل تعتقدين أن الحب يحتاج دائمًا إلى تضحيات؟ ولماذا؟",
        "هل تشعرين بأن الحب دائمًا يكفي في العلاقات؟",
        "هل تعتقدين أن الحب هو أساس كل شيء في الحياة؟ أم توجد أمور أخرى أكثر أهمية؟",
        "كيف تعبرين عن حبك لشخص آخر؟",
        "هل تؤمنين بالحب من أول نظرة؟"
        "هل تفضلين أن تكوني في علاقة طويلة الأمد أم علاقة قصيرة مليئة بالشغف؟",
        "هل تعتقدين أنه يمكن للمحبين العودة بعد الخيانة؟",
        "ما هو أكثر شيء يمكن أن يسبب لكِ الألم في العلاقة؟",
        "كيف تتعاملين مع الشعور بالخيانة في علاقة؟",
        "هل يمكن أن تسامحي شخصًا خانكِ؟ أم أن الخيانة تعني النهاية بالنسبة لك؟",
        "هل تعتقدين أن الخيانة تكون دائمًا متعمدة أم يمكن أن تحدث بشكل غير متوقع؟",
        "هل ترى أن الخيانة في الحب تتعلق بالضعف الشخصي أو ضعف العلاقة؟",
        'هل تعتقدين أن هناك نوعاً من الخيانة "الصغيرة" التي يمكن تجاوزها؟',
        'هل سبق لك أن شعرتِ بأن شخصًا خدعك في علاقة؟ وكيف كان رد فعلك؟',
        "ما هي أكبر قارة من حيث المساحة؟",
        "كم عدد الدول في قارة أفريقيا؟",
        "ما هو اسم البحر الذي يفصل بين السعودية وإيران؟",
        "أين يقع أطول جسر في العالم؟",
        "ما هو أصغر بلد في العالم؟",
        "ما هي الدولة التي تضم أكثر من 50 ولاية؟",
        "متى بدأ العصر الحديدي؟",
        "من كان آخر حكام الدولة الأموية؟",
        "من هو الزعيم الذي قاد الثورة الفرنسية؟",
        'أين وقعت معركة "الأيوبيين" ضد الصليبيين؟',
        "من هو الملك الذي بنى الأهرامات في مصر؟",
        "في أي سنة وقع غزو نابليون لمصر؟",
        'من هو بطل فيلم "أفاتار"؟',
        'ما هو اسم أغنية فيلم "الأسد الملك" الشهيرة؟',
        'ما هي أول لعبة فيديو تم إطلاقها؟',
        'من هو المغني الذي أطلق أغنية "Shape of You"؟',
        'ما هو نوع المخلوق الفضائي في فيلم "ET"؟',
        'ما هو اسم الشخصية الرئيسية في مسلسل "Game of Thrones"؟',
        'في أي سنة تم فتح مكة؟',
        'من هو أول الأنبياء؟',
        'من هو الصحابي الذي لقب بأبي هريرة؟',
        'ما هي أول صلاة فرضت على المسلمين؟',
        'ماذا تعني كلمة "مكة"؟',
        'من هو مؤلف "ألف ليلة وليلة"؟',
        'ما هي عاصمة اليابان؟',
        'من هو مؤسس الدولة العباسية؟',
        'ما هو أطول نهر في العالم؟',
        'من كان أول رئيس للولايات المتحدة الأمريكية؟',
        'ما هو أعلى جبل في العالم؟',
          ]
api_id=input("api_id : ")
api_hash=input("api_hash : ")
ss=input("owner_id : ")
owner_id=int(ss)
stickers_locked = False
photo_locked =False
voice_locked= False
gif_locked =False
storage_channel = None
storage_channel_link = None
time_based_name_active = False
time_based_bio_active = False
auto_save_enabled = False
ststs="فَإِنَّ مَعَ الْعُسْرِ يُسْرًا"
HS=TelegramClient("session_name",api_id,api_hash)
@HS.on(events.NewMessage(pattern=".الاوامر"))
async def menue(event):
    if event.sender_id== owner_id:
        msg='''
--------------------------
`.اوامر الحذف`
`.اوامر الخاص`
`.اوامر الوقتي`
`.اوامر التسلية`
`.اوامر الذاتية`
`.اوامر التخزين`
* Devoleber @hsopyt
--------------------------
'''
        await event.reply(msg)
    else:
        return False
@HS.on(events.NewMessage(pattern=".حذف"))
async def hso(event):
    if event.sender_id== owner_id:pass
    else:return
    se=await event.get_sender()
    args=event.raw_text.split()    
    ch=args[1]
    dls =0
    try:
        async for message in HS.iter_messages(ch):
            await HS.delete_messages(ch,message.id)
            dls+=1
            await asyncio .sleep(0.3)
        await event.reply(f"تم حذف جميع الرسائل : {ch}")
    except Exception as e:""
@HS.on(events.NewMessage)
async def mn2(event):
    if event.sender_id== owner_id:pass
    else:return
    if event.text.lower()==".اوامر الذاتية":
        msg='''
--------------------------
بالرد:
`.واو`
`.ايي`
`.حلو`
`.ذاتيه`
التلقائي:
`.تفعيل الذاتية`
`.تعطيل الذاتية`
* Devoleber @hsopyt
--------------------------
'''
        await event.reply(msg)
    elif event.text.lower()==".اوامر التسلية":
        await event.respond('''
--------------------------
`.كت`
* Devoleber @hsopyt
--------------------------
''')
    elif event.text.lower()==".اوامر الوقتي":
        await event.respond('''
--------------------------
`.تفعيل اسم وقتي`
`.تفعيل بايو وقتي`
`.إيقاف اسم وقتي`
`.إيقاف بايو وقتي`
* Devoleber @hsopyt
--------------------------
''')
    elif event.text.lower()==".اوامر التخزين":
        await event.respond('''
--------------------------
`.تفعيل التخزين`
* Devoleber @hsopyt
--------------------------
''')
    
@HS.on(events.NewMessage(pattern=".اوامر الحذف"))
async def hs1(event):
    if event.sender_id== owner_id:pass
    else:return
    msg='''
ارسل كلمة .حذف + معرف القناة او معرف المستخدم المراد حذف محادثته  مع @
.حذف @user 
'''
    await event.reply(msg)
@HS.on(events.NewMessage(pattern=".اوامر الخاص"))
async def hs2(event):
    if event.sender_id== owner_id:pass
    else:return
    mss='''
--------------------------
.حظر
يستعمل الامر لحظر لمستخدم ارسل الامر مع معرف الشخص بهذا الشكل 
.حظر @user
.فك الحظر
يقوم هذا الامر بفك الحظر عن المستخدم اكتب هذا الامر بهذا الشكل 
.رفع الحظر @user
`.قفل الملصقات`
`.قفل البصمات`
`.قفل الصور`
`.قفل المتحركة`
`.فتح + أسم النوع`
* Devoleber @hsopyt
--------------------------
'''
    await event.reply(mss)
@HS.on(events.NewMessage(pattern=r'^.حظر @([A-Za-z0-9_]+)$'))
async def ban(event):
    if event.pattern_match.group(1):
        username = event.pattern_match.group(1)      
        try:
            user = await HS.get_entity(username)
            await HS(BlockRequest(user))
            await event.respond(f" ابلع تم الدعس : @{username}")
        except Exception as e:
            await event.respond(f"حدث خطأ: {str(e)}")
    else:
        return
@HS.on(events.NewMessage(pattern=r'^.رفع الحظر @([A-Za-z0-9_]+)$'))
async def ban(event):
    if event.sender_id== owner_id:pass
    else:return
    if event.pattern_match.group(1):
        username = event.pattern_match.group(1)      
        try:
            user = await HS.get_entity(username)
            await HS(UnblockRequest(user))
            await event.respond(f" واخيرا تم فك الحظر : @{username}")
        except Exception as e:
            await event.respond(f"حدث خطأ: {str(e)}")
    else:
        return
@HS.on(events.NewMessage)
async def kt(event):
    if event.sender_id==owner_id:pass
    else:return
    if event.text.lower() ==".كت":
        msg=random.choice(file)
        print(msg)
        await event.reply(msg)
    else:return
@HS.on(events.NewMessage)
async def dell_chats_save_photo(event):
    if event.sender_id == owner_id:pass
    else:return
    if (".ذاتية") in event.raw_text:
        await event.delete()
    else:
        return
@HS.on(events.NewMessage)
async def stecrz(event):
    global stickers_locked,photo_locked,voice_locked,gif_locked
    if event.is_private:pass
    else:return
    if event.sender_id == owner_id:
        
        if event.text.lower() == ".قفل الملصقات":
            stickers_locked = True
            await event.reply("الملصقات تم قفلها.")
        elif event.text.lower() == ".فتح الملصقات":
            stickers_locked =False
            await event.reply("الملصقات تم فتحها.")
        elif event.text.lower()==".قفل الصور":
            photo_locked=True
            await event.reply("تم قفل الصور بنجاح")
        elif event.text.lower()==".فتح الصور":
            photo_locked=False
            await event.reply("تم فتح الصور بنجاح")
        elif  event.text.lower()==".قفل البصمات":
            voice_locked=True
            await event.reply("البصمات تم قفلها.")
        elif  event.text.lower()==".فتح البصمات":
            voice_locked=False
            await event.reply("البصمات تم فتحها.")
        elif  event.text.lower()==".قفل المتحركة":
            gif_locked=True
            await event.reply("المتحركة تم قفلها.")
        elif  event.text.lower()==".فتح المتحركة":
            gif_locked=False
            await event.reply("المتحركة تم فتحها.")
    if voice_locked and event.media and isinstance(event.media, MessageMediaDocument):
        if event.media.document.mime_type.startswith("audio/"):
            await event.delete()
            await event.reply("مرحبا كيف حالك انا مساعد السورس الخاص بل مالك تم تخصيصي لحذف البصمات وهية الان مقفولة  انا جدا اعتذر ")
    if gif_locked and event.media and isinstance(event.media,MessageMediaDocument):
        if event.media.document.mime_type.startswith("video/"):
            await event.delete()
            await event.reply("مرحبا كيف حالك انا مساعد السورس الخاص بل مالك تم تخصيصي لحذف المتحركة وهية الان مقفولة  انا جدا اعتذر ")
    if photo_locked and event.media and isinstance(event.media,MessageMediaPhoto):
        await event.delete()
        await event.reply("مرحبا كيف حالك انا مساعد السورس الخاص بل مالك تم تخصيصي لحذف الصور وهية الان مقفولة  انا جدا اعتذر ")
    if stickers_locked and event.media and isinstance(event.media, MessageMediaDocument):
        document = event.media.document
        for attribute in document.attributes:
            if isinstance(attribute, DocumentAttributeSticker):
                await event.delete()
                await event.reply("مرحبا كيف حالك انا مساعد السورس الخاص بل مالك تم تخصيصي لحذف الملصقات وهية الان مقفولة  انا جدا اعتذر ")
                break
@HS.on(events.NewMessage)
async def ch(event):
    global storage_channel, storage_channel_link
    if event.sender_id == owner_id:
        if event.text.lower() == ".تفعيل التخزين":
            await event.reply("من فضلك، أرسل رابط القناة التي ترغب بتفعيلها (رابط قناة عامة أو خاصة).")
            return
        if event.text.lower().startswith("https://t.me/"):
            storage_channel_link = event.text.strip()
            try:
                channel = await HS.get_entity(storage_channel_link)
                if hasattr(channel, 'broadcast') and channel.broadcast:
                    storage_channel = channel
                    await HS(EditTitleRequest(storage_channel.id, "قناة التخزين"))
                    await event.reply(f"تم تفعيل القناة كـ 'قناة التخزين': {storage_channel.title}")
                else:
                    await event.reply("الرابط الذي تم إرساله ليس قناة.")
            except ValueError:
                await event.reply("لم يتم العثور على كائن مرتبط بهذا الرابط.")
            except Exception as e:
                await event.reply(f"حدث خطأ في جلب القناة: {e}")
        return
    if event.is_private:
        if event.sender_id:
            if storage_channel:
                user_id = event.sender_id
                message_text = event.text if event.text else "None"
                user = await HS.get_entity(user_id)
                username = user.username if user.username else "المستخدم ليس لديه اسم مستخدم"
                first_name = user.first_name if user.first_name else "لا يوجد"
                last_name = user.last_name if user.last_name else "لا يوجد"
                message_info = f'''
﹎﹎﹎﹎﹎﹎﹎﹎﹎﹎
𝐇𝐈 𝐓𝐇𝐈𝐒 𝐍𝐄𝐖 𝐌𝐄𝐒𝐒𝐀𝐆𝐄 𝐅𝐑𝐎𝐌
𝐈𝐃 : {user_id}
𝐔𝐒𝐄𝐑𝐍𝐀𝐌𝐄 : @{username}
𝐅𝐈𝐑𝐒𝐓𝐍𝐀𝐌𝐄 : {first_name}
𝑳𝐀𝐒𝐓𝐍𝐀𝐌𝐄 : {last_name}
𝐌𝐄𝐒𝐒𝐀𝐆𝐄 : {message_text}
﹎﹎﹎﹎﹎﹎﹎﹎﹎﹎
                '''
                await HS.send_message(storage_channel, message_info)
                if event.media:
                    await HS.forward_messages(storage_channel, event.message)
            else:
                return
        else:
            return
    else:
        pass
@HS.on(events.NewMessage)
async def my_event_handler(event):
    global time_based_name_active
    if event.sender_id == owner_id:
        if event.text.lower() == ".تفعيل اسم وقتي":
            time_based_name_active = True
            await event.reply("تم تفعيل الاسم الوقت. سيتم تغيير اسم المستخدم تلقائيًا كل دقيقة.")
        elif event.text.lower() == ".إيقاف اسم وقتي":
            time_based_name_active = False
            await event.reply("تم إيقاف الاسم الوقت.")
        return
    if time_based_name_active:
        now = datetime.now()
        time_str = now.strftime("%I:%M")
        await HS(UpdateProfileRequest(first_name=f"{time_str}"))
async def update_time_name():
    while True:
        if time_based_name_active:
            now = datetime.now()
            time_str = now.strftime("%I:%M")
            await HS(UpdateProfileRequest(first_name=f"{time_str}"))
        await asyncio.sleep(60)
@HS.on(events.NewMessage)
async def my_event_handler(event):
    global time_based_bio_active,ststs
    if event.sender_id == owner_id:
        if event.text.lower() == ".تفعيل بايو وقتي":
            time_based_bio_active = True
            await event.reply("تم تفعيل البايو الوقت. سيتم تغيير البايو تلقائيًا كل دقيقة.")
        elif event.text.lower() == ".إيقاف بايو وقتي":
            time_based_bio_active = False
            await event.reply("تم إيقاف البايو الوقت.")
        return
    if time_based_bio_active:
        now = datetime.now()
        time_str = now.strftime("%I:%M") 
        await HS(UpdateProfileRequest(about=f"({ststs}) - {time_str}"))
async def update_time_bio():
    while True:
        if time_based_bio_active:
            now = datetime.now()
            time_str = now.strftime("%I:%M")
            await HS(UpdateProfileRequest(about=f"({ststs}) - {time_str}"))
        await asyncio.sleep(60)
@HS.on(events.NewMessage(pattern=".ذاتيه|.واو|.ايي|.حلو"))
async def save_photo(event):
    if event.sender_id == owner_id:
        if event.reply_to_msg_id:
            reply_msg = await event.get_reply_message()
            if reply_msg.photo:
                file_path = await reply_msg.download_media()
                await HS.send_file(
                    "me",
                    file_path,
                    caption='''😈 - 𝐓𝐇𝐄 𝐈𝐌𝐀𝐆𝐄 𝐖𝐀𝐒 𝐒𝐔𝐂𝐂𝐄𝐒𝐒𝐅𝐔𝑳𝑳𝐘 𝐒𝐀𝐕𝐄𝐃 𝐁𝐘 𝐇𝐀𝐒𝐒𝐎
dev @hsopyt'''
                )
            elif reply_msg.voice:
                file_path = await reply_msg.download_media()
                await HS.send_file(
                    "me",
                    file_path,
                    caption='''🎧 - 𝐓𝐇𝐄 𝐕𝐎𝐈𝐂𝐄 𝐌𝐄𝐒𝐒𝐀𝐆𝐄 𝐖𝐀𝐒 𝐒𝐔𝐂𝐂𝐄𝐒𝐒𝐅𝐔𝑙𝐋𝐘 𝐒𝐀𝐕𝐄𝐃 𝐁𝐘 𝐇𝐀𝐒𝐒𝐎
dev @hsopyt'''
                )
            elif reply_msg.video:
                file_path = await reply_msg.download_media()
                await HS.send_file(
                    "me",
                    file_path,
                    caption='''🎬 - 𝐓𝐇𝐄 𝐕𝐈𝐃𝐄𝐎 𝐖𝐀𝐒 𝐒𝐔𝐂𝐂𝐄𝐒𝐒𝐅𝐔𝑙𝐋𝐘 𝐒𝐀𝐕𝐄𝐃 𝐁𝐘 𝐇𝐀𝐒𝐒𝐎
dev @hsopyt'''
                )
@HS.on(events.NewMessage())
async def get(event):
    global auto_save_enabled
    if event.sender_id == owner_id:
        if event.text.lower() == ".تفعيل الذاتية":
            auto_save_enabled = True
            await event.reply("تم تفعيل الحفظ التلقائي للصور الذاتية.")
        elif event.text.lower() == ".تعطيل الذاتية":
            auto_save_enabled = False
            await event.reply("تم إيقاف الحفظ التلقائي للصور الذاتية.")
    else:
        return
@HS.on(events.NewMessage())
async def auto_save(event):
    global auto_save_enabled
    if auto_save_enabled and event.sender_id != owner_id:
        if event.is_private:pass
        else:return
        if event.photo:
            file_path = await event.download_media()
            await HS.send_file(
                "me",
                file_path,
                caption='''😈 - 𝐓𝐇𝐄 𝐈𝐌𝐀𝐆𝐄 𝐖𝐀𝐒 𝐒𝐔𝐂𝐂𝐄𝐒𝐒𝐅𝐔𝑙𝐋𝐘 𝐒𝐀𝐕𝐄𝐃 𝐁𝐘 𝐇𝐀𝐒𝐒𝐎
dev @hsopyt'''
            )
        elif event.voice:
            file_path = await event.download_media()

            await HS.send_file(
                "me",
                file_path,
                caption='''🎧 - 𝐓𝐇𝐄 𝐕𝐎𝐈𝐂𝐄 𝐌𝐄𝐒𝐒𝐀𝐆𝐄 𝐖𝐀𝐒 𝐒𝐔𝐂𝐂𝐄𝐒𝐒𝐅𝐔𝑙𝐋𝐘 𝐒𝐀𝐕𝐄𝐃 𝐁𝐘 𝐇𝐀𝐒𝐒𝐎
dev @hsopyt'''
            )

        elif event.video:
            file_path = await event.download_media()
            await HS.send_file(
                "me",
                file_path,
                caption='''🎬 - 𝐓𝐇𝐄 𝐕𝐈𝐃𝐄𝐎 𝐖𝐀𝐒 𝐒𝐔𝐂𝐂𝐄𝐒𝐒𝐅𝐔𝑙𝐋𝐘 𝐒𝐀𝐕𝐄𝐃 𝐁𝐘 𝐇𝐀𝐒𝐒𝐎
dev @hsopyt'''
            )
HS.start()
HS.loop.create_task(update_time_name())
HS.loop.create_task(update_time_bio())
HS.run_until_disconnected()            