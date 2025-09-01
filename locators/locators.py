class Locators():
        
    #LogIn_page 

        #By id
    employee_field = 'exampleInputEmail1'
    password_field = 'password'

        #By class_name
    exercise_field = 'selectize-input'
    connection_button = 'button'
    forgot_password_link = 'small auth-text-color ng-binding'
    see_password = 'toggle-password'

    #Forgot_password_Page

        #By class_name
    registration_number = 'form-control ng-pristine ng-untouched ng-empty ng-invalid ng-invald-required'
    New_password_button = 'authButton ng-binging'
    go_back_to_login_link ='small auth-text-color ng-binding'



    #To close any alert box or form
    #By class_name
    x_button = 'close'
    ok_button = 'rc-btn-save ng-binding ng-scope'




    #AfterLoginIn

    #By class_name
    img_profile = '/html/body/ui-view/div[1]/header/ul[2]/li[3]/a/img'
    img_AFB = '/html/body/ui-view/div[1]/header/a'

    #alert box if no data in a section
    # By class_name
    alert_no_data_available = 'ng-confirm-box ng-confirm-hilight-shake ng-confirm-type-animated'
    alert_ok_button = 'btn btn-default'

        #inside img_profile
    #By xpath
    view_profile ='/html/body/ui-view/div[1]/header/ul[2]/li[3]/div/a[1]'
    disconnect_button = '/html/body/ui-view/div[1]/header/ul[2]/li[3]/div/a[2]'
    change_password_button = '/html/body/ui-view/div[1]/header/ul[2]/li[3]/div/a[3]'

        #Menu Options
    #By Xpath
    dashboard_icon ='/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[1]/a' 
    general_setting ='/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/a'
    evaluation_parameter = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/a'
    my_operations = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/a'
    job_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[5]/a'
    manager_operation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[6]/a'
    hr_operation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[6]/a'
    personal = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[8]/a'
    recruitement = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[9]/a'
    administration = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/a'
    load_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[13]/a'
    ocupational_medicine = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[14]/a'
    absence_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[15]/a'
    sanction_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[16]/a'
    mission_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[17]/a'
    training_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/a'


    #Inside dashboard
    #By class_name
    alert_not_yet_employee = 'alert alert-danger ng-binding'

    #Setting
    #LOCATORS
    delete_icon = '.fa-trash.icon-color-delete'
    modify_icon = '.fa-edit.icon-color-edit'
    delete_confirm_button = '//button[@class="btn btn-red"]'
    consult_icon = '.fa-file-text-o.icon-color-info'
    

    #timer
    attent = 3





