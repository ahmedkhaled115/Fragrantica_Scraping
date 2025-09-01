import scrapy
from bs4 import BeautifulSoup
import lxml.etree as ET


class FragranticaSpider(scrapy.Spider):
    name = "fragrantica"
    custom_settings = {
        'FEED_URI': f'fragrantica_data2.csv',
        'FEED_FORMAT': 'csv',
        'FEED_EXPORT_ENCODING': 'utf-8-sig',
    }

    def start_requests(self):
        with open('urls.txt') as f:
            urls = f.read().splitlines()
        for url in urls:
            yield scrapy.Request(url=url, callback=self.parse)

        
    def parse(self, response):
        breakpoint()
        soup = BeautifulSoup(response.text, 'html.parser')
        dom = ET.HTML(response.text)
        product_name = soup.select_one('your_selector').text.strip()
        main_accords = ", ".join([m.text for m in soup.select('your_selector')])
        # accords = ', '.join([a.text for a in main_accords])
        product_image = soup.select_one('your_selector').get('your_selector')
        try:
            rating = soup.select_one('your_selector').text
        except:
            rating = None

        try:
            rating_count = soup.select_one('your_selector').text
        except:
            rating_count = 'N/A'
        try:
            description = soup.select_one('your_selector').text
        except:
            description = 'N/A'
        try:
            sup_description = soup.select_one('your_selector').text
        except:
            sup_description = 'N/A'
        brand = ''.join(dom.xpath('your_selector'))   
        top_nots = ', '.join([txt.strip() for txt in dom.xpath("your_selector") if txt.strip() !='']).strip()
        Middle_Notes = ', '.join([txt.strip() for txt in dom.xpath("your_selector") if txt.strip() !='']).strip()
        Base_Notes = ', '.join([txt.strip() for txt in dom.xpath("your_selector") if txt.strip() !='']).strip()
        reviews_body = [txt.strip() for txt in dom.xpath("your_selector") if txt.strip() !='']
        # up to 15 reviews
        review_1 = ', '.join(reviews_body[:1])
        review_2 = ', '.join(reviews_body[1:2])
        review_3 = ', '.join(reviews_body[2:3])
        review_4 = ', '.join(reviews_body[3:4])
        review_5 = ', '.join(reviews_body[4:5])
        review_6 = ', '.join(reviews_body[5:6])
        review_7 = ', '.join(reviews_body[6:7])
        review_8 = ', '.join(reviews_body[7:8])
        review_9 = ', '.join(reviews_body[8:9])
        review_10 = ', '.join(reviews_body[9:10])
        review_11 = ', '.join(reviews_body[10:11])
        review_12 = ', '.join(reviews_body[11:12])
        review_13 = ', '.join(reviews_body[12:13])
        review_14 = ', '.join(reviews_body[13:14])
        review_15 = ', '.join(reviews_body[14:15])
        yield{
            'product_name': product_name,
            'main_accords': main_accords,
            'brand': brand,
            'description': description,
            'sup_description': sup_description,
            'rating': rating,
            'rating_count': rating_count,
            'product_image': product_image,
            'top_nots': top_nots,
            'Middle_Notes': Middle_Notes,
            'Base_Notes': Base_Notes,
            'review_1': review_1,
            'review_2': review_2,
            'review_3': review_3,
            'review_4': review_4,
            'review_5': review_5,
            'review_6': review_6,
            'review_7': review_7,
            'review_8': review_8,
            'review_9': review_9,
            'review_10': review_10,
            'review_11': review_11,
            'review_12': review_12,
            'review_13': review_13,
            'review_14': review_14,
            'review_15': review_15,
            'link': response.url
        }