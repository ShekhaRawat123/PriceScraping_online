from playwright.sync_api import sync_playwright
from flask import Flask, jsonify,render_template
import os


def scrape_flipkart_search():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless = False)
        
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                       "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 800}
        )
        file_path = ("inner.html")
        

        page = context.new_page()
        print("oping page ....")
        # page.goto(url,  wait_until = "domcontentloaded")
        page.goto(f"file:///{os.path.abspath(file_path)}", wait_until="domcontentloaded")

        ul = page.locator(".srp-results.srp-list.clearfix")
        
        results = []
        ul.wait_for(timeout = 10000)
        
        main_lis = ul.locator('li.s-card.s-card--horizontal.s-card--dark-solt-links-blue')
        total_li = main_lis.count()
        for i in range(total_li):
            name = price = image = link = None

            li = main_lis.nth(i)
            
            try:
                first_span = li.locator("span.su-styled-text.primary.default").first  
                name = first_span.inner_html()             
            except:
                print("no title find in this lis")
            
            

            try:
                price_ele = li.locator("span.su-styled-text.primary.bold.large-1.s-card__price").first 

                price_text = price_ele.inner_text().replace("$", "").replace(",", "").strip()
                price = int(float(price_text))   # convert to int

            except:    
                print("find nothing")

            try:
                img_ele = li.locator("a.s-card__link.image-treatment img.s-card__image")
                image = img_ele.get_attribute("src")
                
            except:
                print("nothing inside of it")

            try:
                product_ele =  li.locator("a.s-card__link.image-treatment").first
                link = product_ele.get_attribute("href")
                

            except:
                print("no link find")  
            if name and price :
                results.append(
                {
                        "name": name,                      
                        "price": price,
                        "image": image,
                        "link": link,
                        "source": "Ebay",
                        

                }

                )
        browser.close()
    return results           


    

    
    
url = "https://www.ebay.com/sch/i.html?_nkw=laptop+under+5000&_sacat=0&_from=R40&_trksid=p2334524.m570.l1313&_odkw=laptop+under+500"
    





        
                   

              




