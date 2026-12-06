"""Leksikon bersama kelas Mandarin Senin 7 Des 2026: makanan dan minuman (HSK 1). Dipakai Listening-13, Vocab-12, Grammar+Writing-12."""
import zhlib
from zhlib import Sent

zhlib.LEX.update({
 # pronomina, dasar
 '我':'wǒ','你':'nǐ','您':'nín','他':'tā','她':'tā','我们':'wǒ men','你们':'nǐ men','他们':'tā men','她们':'tā men','大家':'dà jiā',
 '好':'hǎo','你好':'nǐ hǎo','您好':'nín hǎo','谢谢':'xiè xie','不客气':'bú kè qi','对不起':'duì bu qǐ','没关系':'méi guān xi','再见':'zài jiàn','请':'qǐng','请问':'qǐng wèn',
 '是':'shì','不':'bù','没有':'méi yǒu','有':'yǒu','也':'yě','都':'dōu','和':'hé','还':'hái','很':'hěn','太':'tài','非常':'fēi cháng','真':'zhēn',
 '这':'zhè','那':'nà','这个':'zhè ge','那个':'nà ge','这里':'zhè li','那里':'nà li','什么':'shén me','谁':'shéi','哪':'nǎ','哪个':'nǎ ge','哪儿':'nǎr','几':'jǐ','多少':'duō shao','怎么样':'zěn me yàng',
 '的':'de','了':'le','吗':'ma','呢':'ne','吧':'ba','一':'yī','二':'èr','两':'liǎng','三':'sān','四':'sì','五':'wǔ','六':'liù','七':'qī','八':'bā','九':'jiǔ','十':'shí','零':'líng',
 '块':'kuài','元':'yuán','钱':'qián','个':'gè','杯':'bēi','点':'diǎn','半':'bàn','分':'fēn','本':'běn','只':'zhī',
 # waktu, tempat
 '今天':'jīn tiān','明天':'míng tiān','昨天':'zuó tiān','现在':'xiàn zài','时候':'shí hou','早上':'zǎo shang','中午':'zhōng wǔ','下午':'xià wǔ','晚上':'wǎn shang','上午':'shàng wǔ',
 '星期':'xīng qī','星期六':'xīng qī liù','星期天':'xīng qī tiān','年':'nián','月':'yuè','号':'hào','天':'tiān',
 '在':'zài','去':'qù','来':'lái','到':'dào','回':'huí','家':'jiā','学校':'xué xiào','商店':'shāng diàn','店':'diàn','超市':'chāo shì','饭店':'fàn diàn','医院':'yī yuàn','公司':'gōng sī',
 # orang
 '妈妈':'mā ma','爸爸':'bà ba','哥哥':'gē ge','姐姐':'jiě jie','弟弟':'dì di','妹妹':'mèi mei','朋友':'péng you','同学':'tóng xué','老师':'lǎo shī','学生':'xué sheng','先生':'xiān sheng','女士':'nǚ shì','孩子':'hái zi','儿子':'ér zi','女儿':'nǚ ér','小朋友':'xiǎo péng you',
 # kata kerja umum
 '想':'xiǎng','要':'yào','不要':'bú yào','喜欢':'xǐ huan','爱':'ài','买':'mǎi','卖':'mài','给':'gěi','看':'kàn','听':'tīng','说':'shuō','做':'zuò','做饭':'zuò fàn','找':'zhǎo','叫':'jiào','知道':'zhī dào','觉得':'jué de','可以':'kě yǐ','会':'huì','能':'néng','开':'kāi','住':'zhù','学习':'xué xí','工作':'gōng zuò','认识':'rèn shi','问':'wèn','睡觉':'shuì jiào','休息':'xiū xi','坐':'zuò','等':'děng',
 # tema: makanan dan minuman
 '吃':'chī','喝':'hē','饭':'fàn','米饭':'mǐ fàn','菜':'cài','水':'shuǐ','茶':'chá','好吃':'hǎo chī','杯子':'bēi zi','面包':'miàn bāo','鸡蛋':'jī dàn','牛奶':'niú nǎi','饺子':'jiǎo zi','包子':'bāo zi','水果':'shuǐ guǒ','苹果':'píng guǒ',
 '早饭':'zǎo fàn','午饭':'wǔ fàn','晚饭':'wǎn fàn','做饭':'zuò fàn','面条儿':'miàn tiáor','东西':'dōng xi',
 '热':'rè','冷':'lěng','多':'duō','少':'shǎo','大':'dà','小':'xiǎo','贵':'guì','便宜':'pián yi','高兴':'gāo xìng','忙':'máng','漂亮':'piào liang','好看':'hǎo kàn','好玩儿':'hǎo wánr',
 # nama tokoh
 '小红':'xiǎo hóng','小明':'xiǎo míng','大卫':'dà wèi','王先生':'wáng xiān sheng','李老师':'lǐ lǎo shī','小王':'xiǎo wáng','小李':'xiǎo lǐ',
})
# kata kunci tema: warna tetap (1..7); dipakai sama di Listening, Vocab, Grammar+Writing
zhlib.FIX.update({'吃':1,'喝':2,'饭':3,'米饭':4,'菜':5,'水':6,'茶':7,'好吃':3,'饭店':5,'杯子':4,'面包':6,'鸡蛋':7,'牛奶':2,'饺子':1,'想':5,'要':4})
S = Sent
