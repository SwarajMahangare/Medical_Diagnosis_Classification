from flask import Flask , render_template , request
import pickle
app = Flask(__name__)

model=pickle.load(open('model.pkl','rb'))

@app.route('/',methods=['GET','POST'])

def home():
    if request.method=='GET':
        return render_template('index.html')

    elif request.method == 'POST':
        v1 = int(request.form['inp1'])
        v2 = int(request.form['inp2'])
        v3 = int(request.form['inp3'])
        v4 = int(request.form['inp4'])
        v5 = int(request.form['inp5'])
        v6 = int(request.form['inp6'])
        print(v6)
        v7 = int(request.form['inp7'])
        # if v7=='occasional':
        #     v7=0
        # elif v7=='regular':
        #     v7=1
        # elif v7=='no':
        #     v7=2
        # else:
        #     v7=3

        v8 = int(request.form['inp8'])

        # if v8 == 'high':
        #     v8=0
        # elif v8 =='medium':
        #     v8=1
        # elif v8 == 'low':
        #     v8=2
        # else:
        #     v8=3

        res=model.predict([[v1,v2,v3,v4,v5,v6,v7,v8]])
        if res[0]==0:
            res_1='Diabetes'
        elif res[0]==1:
            res_1='HeartDisease'
        else:
            res_1='Healthy'

        return render_template('result.html',res1=res_1)

# app.run(debug=True)




