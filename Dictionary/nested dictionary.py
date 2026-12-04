company={
    'employ1':{
        'name':"plabon roy",
        'salary':1000000,
        'department':'computer science and engineering'
    },
    'employ2':{
        'name':'roy',
        'salary':10000,
        'department':'nothing'
    }
}
print(company['employ1']['salary'])           #nested value access
company['employ2']['department']='economics'  #nested value change
for key, value in company.items():            #item access
    print(key)
    for a,b in value.items():                 #nested item access
        print(a,b)