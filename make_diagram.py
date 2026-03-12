from PIL import Image, ImageDraw
import os
os.makedirs('diagrams', exist_ok=True)
# create image
w,h=400,300
img=Image.new('RGB',(w,h),'white')
d=ImageDraw.Draw(img)
# draw rectangles for dims and fact
coords={'dim_country':(20,50,140,100),'dim_seniority':(20,170,140,220),
        'dim_technology':(260,50,380,100),'dim_date':(260,170,380,220),
        'fact':(150,110,250,190)}
for name,(x1,y1,x2,y2) in coords.items():
    d.rectangle([x1,y1,x2,y2],outline='black',width=2)
    d.text((x1+5,y1+5), name if name!='fact' else 'fact_applications', fill='black')
# draw lines
for key in ['dim_country','dim_seniority','dim_technology','dim_date']:
    x1,y1,x2,y2=coords[key]
    fx1,fy1,fx2,fy2=coords['fact']
    d.line([ (x2,(y1+y2)/2), (fx1,(fy1+fy2)/2) ],fill='black',width=2)
img.save('diagrams/star_schema.png')
print('Generated diagram at diagrams/star_schema.png')
