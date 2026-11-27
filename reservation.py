# #=============Topic: Apply Conditional Logics======================
# #------------------------------
#  #Task 1: Using AND operatos
# #------------------------------

# #1-Create variables for passenger details:-
# '''
# passanger_age = 25
# ticket_confirmed = True
# '''
# #2- Apply AND logical operator:-
# '''
# passanger_age = int(input("Enter your age="))
# ticket_confimed = str(input("Enter True or FALSE="))

# if passanger_age >=18 and ticket_confimed:
#    print("Passanger eligible for travel")
# else:
#    print("passanger is not eligible for trevell")
# '''
# '''
# #----------------------------------
# #Task 2: Using OR Operator
# #----------------------------------

# confirmed_seat = str(input("Enter Yes or Not:"))
# rac_seat = str(input("Enter True or False:"))

# if confirmed_seat or rac_seat:
#   print("Reservation Avialable")
# '''
# #--------------------------------------
# #Task 3: Using NOT Operator
# #--------------------------------------

# #Create cancellation status variable:-

# ticket_cancelled = False

# #2 Apply NOT logical operator:-

# # if not ticket_cancelled:
# #   print("Ticket is Active")

# #---------------------------------------------------
# #Task 4:Apply Reservation Rules for Senior Citizens
# #-----------------------------------------------------
# #1 Create passenger details

# # passanger_age = 65
# # payment_completed = True


# #2-Apply reservation condition

# # if passanger_age >= 60 and payment_completed:
# #   print("Senior Citizen Reservation Approved")

# # -----------------------------------------
# # Task 6: Build Ticket Confirmation System
# # ------------------------------------------
# # 1-Create reservation details

# available_seat = 5
# payment_status = True

# if available_seat > 0 and payment_status:
#   print("Ticket Confirmed Successfully")
# else:
#   print("Reservation Falled")

# #Task 6: Check Passenger Eligibility for Tatkal Booking
# # Create Passenger Details

# valid_id_proof = True
# booking_time_valid = True

# if valid_id_proof and booking_time_valid:
#    print("Tatkal Booking Allowed")
# else:
#    print("Tatkal Booking Denied")
# # 

# # Task 7: Build Final Reservation Rule Validation Module

# passenger_name = "Rahul Sharma"
# passenger_age = 30
# available_seats = 2
# payment_completed = True
# ticket_cancelled = False

# # Apply final reservation validation




# if (
#    passenger_age >= 18 and
#    available_seats > 0 and
#    payment_completed and
#    not ticket_cancelled
# ):
#    print("===================================")
#    print(" Indian Railways Reservation ")
#    print("===================================")
#    print("Passenger Name :", passenger_name)
#    print("Reservation Status : Confirmed")
# else:
#    print("Reservation Failed")

  
