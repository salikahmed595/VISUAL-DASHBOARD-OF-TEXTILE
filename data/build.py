import json
def w(name, rows): json.dump(rows, open(name,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
w('summary.json',[{"period":"November 2026","yield_pct":91.5,"yield_target":94.0,"waste_cost_pct":5.8,"waste_limit":4.5,
 "net_waste_pkr":6841388,"rec_low_month":2258912,"rec_high_month":3285416,"rec_low_year":27106946,"rec_high_year":39424991,
 "first_grade_pct":91.5,"conversion_loss_pct":8.1,"unaccounted_pct":0.4}])
M=lambda metric,result,threshold,direction,rv,lv:dict(metric=metric,result=result,threshold=threshold,direction=direction,result_value=rv,limit_value=lv)
w('metrics.json',[
 M("Material yield","91.5%","≥ 94.0%","min",91.5,94.0),
 M("Waste cost % of material cost","5.8%","≤ 4.5%","max",5.8,4.5),
 M("Seconds and downgrade rate","3.0%","≤ 2.5%","max",3.0,2.5),
 M("Weighted seconds discount","28.6%","≤ 15.0%","max",28.6,15.0),
 M("Yarn consumption variance","3.1%","≤ 2.0%","max",3.1,2.0),
 M("Chemical vs recipe variance","4.1%","≤ 3.0%","max",4.1,3.0),
 M("Scrap and remnant recovery rate","12.8%","≥ 70%","min",12.8,70.0),
 M("Unaccounted material","0.43%","≤ 0.5%","max",0.43,0.5),
 M("FG stock accuracy","98.9%","≥ 98%","min",98.9,98.0),
 M("RM stock accuracy","99.3%","≥ 98%","min",99.3,98.0),
 M("RM ledger vs ERP gap","−310 kg / PKR −280,550","= 0","zero",-310,0),
 M("Cutting loss % (marker-efficiency proxy)","2.18%","info only","info",2.18,None),
 M("True marker efficiency","Not calculated","needs CAD marker data","gap",None,None)])
def F(i,name,tier,ex,lo,hi,yr,sc,owner,days,kpi,problem,actions):
  return dict(id=i,finding=name,tier=tier,excess_pkr=ex,rec_low=lo,rec_high=hi,per_year_mid=yr,score=sc,owner=owner,deadline_days=days,kpi=kpi,problem=problem,actions=actions)
w('findings.json',[
 F("F01","Scrap and remnants written off","Plan",1922133,895703,1280130,13055001,6.8,"Stores / commercial manager",30,"Scrap recovery rate above 70%","PKR 3,137,046 of scrap and remnants is written off instead of sold.",
   ["Sign a scrap-buyer contract — collect offers from three buyers","Segregate waste at source: cutting remnant, fabric defect, sampling, shrinkage, trial lot","Sell it instead of writing it off and track recovery per category every month"]),
 F("F02","Seconds sold below standard price","Plan",765875,229763,382938,3676200,6.3,"Sales head with QC",30,"Weighted seconds discount below 15%","Seconds sell 28.6% below standard price; the allowed discount is 15%.",
   ["Set a price list and an approval step for seconds (Fleece, Pique, Rib/Interlock, Single Jersey)","Offer every lot to at least three buyers","Re-inspect grading on a sample of each lot"]),
 F("F03","Poly-Cotton Yarn 20/1 overuse on line K3","Plan",1218112,730867,974490,10232141,5.5,"Knitting/production manager with planning",30,"Poly-Cotton Yarn 20/1 variance below 2%","Poly-Cotton Yarn 20/1 is issued 5.7% above standard on K3.",
   ["Re-check the standard rate (BOM) for Poly-Cotton Yarn 20/1","Weigh the issue at the store on line K3","Hold a weekly review of issue vs standard per order"]),
 F("F04","Reactive Dye (blend) overuse on line D2","Monitor",264280,158568,211424,2219956,4.5,"Dye-house manager with the lab",30,"Issue vs recipe below 3%","Reactive Dye (blend) is issued 9.1% above recipe on D2.",
   ["Add recipe dosing control on D2: auto-dispense or weigh-and-confirm each batch","Alert when dosing is more than 3% above recipe"]),
 F("F05","Finished-goods stock shortage","Monitor",151049,30210,75525,634406,4.5,"Warehouse manager",21,"FG stock accuracy above 98%","FG count is below system stock on 3 orders (153 kg short).",
   ["Run a weekly cycle count on finished goods","Reconcile dispatch gate passes with system sales the same day"]),
 F("F06","Unaccounted material","Monitor",379210,113763,227526,2047733,4.4,"Cost accountant with stores",45,"Unaccounted material below 0.5%","3 orders have 384 kg issued that is in neither verified output nor QC records.",
   ["Start a lot-wise material balance at order close (issued = good output + QC + scrap)","Add a gate-pass check for scrap and sample removals"]),
 F("F07","RM ledger vs ERP gap: CVC Yarn 28/1","Monitor",0,0,0,0,4.2,"",None,"","The RM ledger is 310 kg (PKR 280,550) below ERP for CVC Yarn 28/1. It is a control fix with no recoverable value.",[]),
 F("F08","Glauber Salt overuse on line D2","Monitor",43995,26397,35196,369560,4.1,"Dye-house manager with the lab",30,"Glauber Salt issue vs recipe below 3%","Glauber Salt is issued 5.4% above recipe on D2.",
   ["Add recipe dosing control on D2: auto-dispense or weigh-and-confirm each batch","Alert when dosing is more than 3% above recipe"]),
 F("F09","Cotton Combed Yarn 30/1 overuse on line K2","Monitor",104055,62433,83244,874065,3.5,"",None,"","Overuse on line K2. The report gives no separate recommendation.",[]),
 F("F10","CVC Yarn 28/1 overuse on line K2","Monitor",18679,11208,14943,156905,3.4,"",None,"","Overuse on line K2. The report gives no separate recommendation.",[])])
w('losses.json',[dict(category=c,qty_kg=q,gross_pkr=g,recovery_pkr=r,net_loss_pkr=n) for c,q,g,r,n in [
 ("Cutting end loss",1479,1477536,369290,1108246),("Cutting remnant",1023,1024519,242535,781984),("Excess production",323,343659,81170,262489),
 ("Fabric defect",1711,1717760,80570,1637190),("Sampling",283,288078,0,288078),("Second grade",3256,3293858,2343383,950475),
 ("Shrinkage",1153,1159522,0,1159522),("Trial lot",160,157408,0,157408)]])
w('consumption.json',[dict(material=m,kind=k,standard_pkr=s,issued_pkr=i,variance_pkr=v,variance_pct=p,limit_pct=2.0 if k=="yarn" else 3.0) for m,k,s,i,v,p in [
 ("Poly-Cotton Yarn 20/1","yarn",32614400,34484800,1870400,5.7),("Reactive Dye (blend)","chemical",9139950,9587400,447450,4.9),
 ("Glauber Salt","chemical",3976680,4094232,117552,3.0),("CVC Yarn 28/1","yarn",31247840,31868670,620830,2.0),
 ("Cotton Combed Yarn 30/1","yarn",35341800,35969245,627445,1.8),("Silicone Softener","chemical",1004860,1013320,8460,0.8)]])
w('hotspots.json',[dict(line=l,index=x) for l,x in [("F1",1.58),("SMP",1.51),("F2",1.37),("C1",1.28),("K1",0.98),("C2",0.96),("K2",0.84),("D1",0.80),("K3",0.78),("D2",0.76)]])
