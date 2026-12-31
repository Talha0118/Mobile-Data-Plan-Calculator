#  Question 3: Mobile Data Plan Calculator

data_usage = int(input('Enter Monthly Data Usage (GB): '))
plan_type = (input('Enter Plan Type (Basic/Standard/Premium): ')).lower()

if data_usage < 0:
    print("Invalid Data Usage...")
    
else:
    
    if plan_type == 'basic':
        included_data = 20
        plan_change = 199
        
    elif plan_type == 'standard':
        included_data = 50
        plan_change = 399
        
    elif plan_type == 'premium':
        included_data = 100
        plan_change = 699
    
    else:
        included_data = 0
        plan_change =0
        print("Invalid Plan Type...")
        
    if plan_change != 0:
        
        if data_usage > included_data:
            extra_data = data_usage - included_data
            extra_charge = extra_data * 10
            
        else:
            extra_data = 0
            extra_charge = 0
            
        if extra_data > 20:
            penalty = 100
        
        else:
            penalty = 0
            
        total_amount = plan_change + extra_charge + penalty
        
        print("\n----- Mobile Data Plan Bill -----")
        print("Plan Charge: ₹", plan_change)
        print("Extra Data:", extra_data, 'GB')
        print("Extra Data Charge:", extra_charge)
        print("Penalty:", penalty)
        print("Total Payable Amount: ₹", total_amount)