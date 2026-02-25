import pandas as pd
import plotly.express as px
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')

st.set_page_config(page_title='SuperStore!!!',page_icon=':bar_chart',layout='wide')
st.title('Employee Attrition Dashboard')
st.markdown('<style>div.block-container{pandding-top:lrem;}</style>',unsafe_allow_html=True)


# If loading a local file
data = pd.read_csv("HRData.csv")

# If using a Streamlit file uploader
uploaded_file = st.file_uploader("Choose an Excel file")
if uploaded_file:
    data = pd.read_csv(uploaded_file, encoding='ISO-8859-1')
    
    
    
# Use "small", "medium", or "large"
with st.sidebar:
    st.image('logo.webp', width=100)
    st.header("Choose your filter:")
    department = st.multiselect("Pick your Department", data['Department'].unique())
    st.subheader("Choose Education Field")
    education_field = st.multiselect("Pick your Education Field", data['Education Field'].unique())
    st.subheader("Choose Job Role")
    job_role = st.multiselect("Pick your Job Role", data['Job Role'].unique())
    st.subheader("Follow Mk Singh")
    st.markdown("[LinkedIn](http://www.linkedin.com/in/motilal-das-42b4a9254)")
    st.markdown("[GitHub](https://github.com/MkSingh431)")

# Ensure attrition binary exists on the base data
data['Total Attrition'] = data['Attrition'].map({'Yes': 1, 'No': 0})

# Apply filters to create a single filtered dataframe `df` used by all charts
df = data.copy()
if department:
    df = df[df['Department'].isin(department)]
if education_field:
    df = df[df['Education Field'].isin(education_field)]
if job_role:
    df = df[df['Job Role'].isin(job_role)]

# layout columns
col1, col2, col3, col4, col5 = st.columns((5))

with col1:
    with st.container():
        Total_Employees = int(df['Employee Count'].count())
        label_color = "#F18C10"
        value_color = "#0047AB"
        html_metric = f"""
        <div>
        <p style="color: {label_color}; font-size: 20px; margin-bottom: -10px;">Total Employees</p>
        <h2 style="color: {value_color}; font-size: 2rem;">{Total_Employees}</h2>
        </div>
        """
        st.markdown(html_metric, unsafe_allow_html=True)

with col2:
    with st.container():
        Total_Attrition = int(df['Total Attrition'].sum())
        lebel_color = "#F18C10"
        value_color = "#0047AB"
        html_metric = f"""
        <div>
        <p style="color: {lebel_color}; font-size: 20px; margin-bottom: -10px; ">Attrition</p>
        <h2 style="color: {value_color}; font-size: 2rem;">{Total_Attrition}</h2>
        </div>
        """
        st.markdown(html_metric, unsafe_allow_html=True)

with col3:
    with st.container():
        Active_Employee = int(df['CF_current Employee'].sum())
        lebel_color = "#F18C10"
        value_color = "#0047AB"
        html_metric = f"""
        <div>
        <p style="color: {lebel_color}; font-size: 20px; margin-bottom: -10px;">Active Employees</p>
        <h2 style="color: {value_color}; font-size: 2rem;">{Active_Employee}</h2>
        </div>
        """
        st.markdown(html_metric, unsafe_allow_html=True)

with col4:
    with st.container():
        Attrition_Rate = df['Total Attrition'].mean() * 100 if len(df) > 0 else 0
        label_color = "#F18C10"
        value_color = "#0047AB"
        html_metric = f"""
        <div>
        <p style="color: {label_color}; font-size: 20px; margin-bottom: -10px;">Attrition Rate</p>
        <h2 style="color: {value_color}; font-size: 2rem;">{Attrition_Rate:.0f}%</h2>
        </div>
        """
        st.markdown(html_metric, unsafe_allow_html=True)

with col5:
    with st.container():
        average_age = df['Age'].mean() if len(df) > 0 else 0
        label_color = "#F18C10"
        value_color = "#0047AB"
        html_metric = f"""
        <div>
            <p style="color: {label_color}; font-size: 20px; margin-bottom: -10px;">Average Age</p>
            <h2 style="color: {value_color}; font-size: 2rem;">{average_age:.2f}</h2>
        </div>
        """
        st.markdown(html_metric, unsafe_allow_html=True)

chart1, chart2 = st.columns(2)

# Assuming 'data' and 'chart1' are already defined earlier in your script
with chart1:
    # 1. Header inside the column
    st.markdown("#### Attrition by Gender")
    
    # 2. Data aggregation (Truth check: ensure Attrition_Binary is 0/1)
    total_emp = df['Employee Count'].sum()
    if total_emp == 0:
        gender_attrition = pd.Series(dtype=float)
    else:
        gender_attrition = df.groupby('Gender')['Employee Count'].sum() / total_emp

    # 3. Merged Layout Container with a border
    with st.container(border=True):
        # Split into two main halves: Left for Female, Right for Male
        left_side, right_side = st.columns(2)

        # --- Female Section ---
        with left_side:
            f_col_chart, f_col_icon = st.columns([2, 1])
            
            with f_col_chart:
                val_f = gender_attrition.get('Female', 0)
                fig_f, ax_f = plt.subplots(figsize=(2, 2))
                ax_f.pie([val_f, 1-val_f], colors=['#C04090', '#EEEEEE'], 
                         startangle=90, wedgeprops={'width': 0.3})
                ax_f.text(0, 0, f"{val_f:.0%}", ha='center', va='center', 
                          fontsize=12, fontweight='bold', color='white' if st.get_option("theme.base") == "dark" else "black")
                fig_f.patch.set_alpha(0) # Transparent background for dark mode
                st.pyplot(fig_f)
                
            with f_col_icon:
                st.markdown("<h2 style='text-align: center; margin-top: 20px;'>👩</h2>", unsafe_allow_html=True)
                st.caption("Female")

        # --- Male Section ---
        with right_side:
            m_col_icon, m_col_chart = st.columns([1, 2])
            
            with m_col_icon:
                st.markdown("<h2 style='text-align: center; margin-top: 20px;'>👨</h2>", unsafe_allow_html=True)
                st.caption("Male")
                
            with m_col_chart:
                val_m = gender_attrition.get('Male', 0)
                fig_m, ax_m = plt.subplots(figsize=(2, 2))
                ax_m.pie([val_m, 1-val_m], colors=['#205090', '#EEEEEE'], 
                         startangle=90, wedgeprops={'width': 0.3})
                ax_m.text(0, 0, f"{val_m:.0%}", ha='center', va='center', 
                          fontsize=12, fontweight='bold', color='white' if st.get_option("theme.base") == "dark" else "black")
                fig_m.patch.set_alpha(0)
                st.pyplot(fig_m)
                
with chart2:
    st.markdown("#### Education wise Attrition")
    
    # 1. Grouping and sorting (Sorting makes the "Education wise" trend obvious)
    education_attrition = df.groupby('Education')['Total Attrition'].sum().sort_values(ascending=True)
    
    # 2. Creating the figure
    fig, ax = plt.subplots(figsize=(9, 4))
    
    # 3. Plotting Horizontal Bars (barh)
    bars = ax.barh(
        education_attrition.index, 
        education_attrition.values, 
        color=['#4B2C20', "#F84B07", "#22BAD8", '#AB8C80', "#9BF123"], # Matching the dark earthy tone in your image
        height=0.6
    )
    
    # 4. Adding Value Labels at the end of each bar
    ax.bar_label(bars, padding=5, fontsize=10, fontweight='bold')
    
    # 5. Styling to match your image
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.xaxis.set_visible(False) # Hide X-axis since we have bar labels
    
    # Background transparency for Streamlit
    fig.patch.set_alpha(0)
    ax.set_facecolor('none')
    
    plt.tight_layout()
    st.pyplot(fig)    
    
                
col1, col2 = st.columns(2)

with col1:
    with st.expander("View data of Attrition by Gender:"):
        gender_attrition_df = df.groupby('Gender', as_index=False)['Employee Count'].sum()
        st.write(gender_attrition_df.T.style.background_gradient(cmap="Blues"))
        csv = gender_attrition_df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Data", data=csv, file_name="Attrition_by_Gender.csv", mime="text/csv")

with col2:
    with st.expander("View data of Attrition by Education:"):
        education_attrition_df = df.groupby('Education', as_index=False)['Total Attrition'].sum()
        st.write(education_attrition_df.T.style.background_gradient(cmap="Blues"))
        csv = education_attrition_df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Data", data=csv, file_name="Attrition_by_Education.csv", mime="text/csv")
 

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Attrition by Job Role")
    job_role_attrition = df.groupby('Job Role')['Total Attrition'].sum().sort_values(ascending=True)
    
    fig, ax = plt.subplots(figsize=(9, 6)) # Increased height for more roles
    
    # Fix: Matplotlib needs a list of colors or a single color
    colors = ['#C04090', '#205090', '#F18C10', '#0047AB', '#888888', '#2E8B57', '#DAA520']
    
    bars = ax.barh(
        job_role_attrition.index, 
        job_role_attrition.values, 
        color=colors[:len(job_role_attrition)], 
        height=0.7
    )
    
    ax.bar_label(bars, padding=5, fontsize=10, fontweight='bold')
    
    # Styling
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.xaxis.set_visible(False)
    
    fig.patch.set_alpha(0)
    ax.set_facecolor('none')
    plt.tight_layout()
    st.pyplot(fig)


with col2:
    st.markdown("#### Attrition by Department")
    department_attrition = df.groupby('Department')['Total Attrition'].sum().sort_values(ascending=True)
    
    fig, ax = plt.subplots(figsize=(9, 6))
    
    # Fix: Matplotlib needs a list of colors or a single color
    colors = ['#C04090', '#205090', '#F18C10']
    
    bars = ax.barh(
        department_attrition.index, 
        department_attrition.values, 
        color=colors[:len(department_attrition)], 
        height=0.7
    )
    
    ax.bar_label(bars, padding=5, fontsize=10, fontweight='bold')
    
    # Styling
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.xaxis.set_visible(False)
    
    fig.patch.set_alpha(0)
    ax.set_facecolor('none')
    plt.tight_layout()
    st.pyplot(fig)
                
col1, col2 = st.columns(2)

with col1:
    with st.expander("View data of Attrition by Job Role:"):
        job_role_attrition_df = df.groupby('Job Role', as_index=False)['Total Attrition'].sum()
        st.write(job_role_attrition_df.T.style.background_gradient(cmap="Blues"))
        csv = job_role_attrition_df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Data", data=csv, file_name="Attrition_by_Job_Role.csv", mime="text/csv")

with col2:
    with st.expander("View data of Attrition by Department:"):
        department_attrition_df = df.groupby('Department', as_index=False)['Total Attrition'].sum()
        st.write(department_attrition_df.T.style.background_gradient(cmap="Blues"))
        csv = department_attrition_df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Data", data=csv, file_name="Attrition_by_Department.csv", mime="text/csv")

st.divider()
col1, col2 = st.columns(2)
with col1:
    st.markdown("#### Attrition by Age Group")
    
 # than by value to show the trend over a lifespan.
    attrition_age = df.groupby('CF_age band')['Total Attrition'].sum()

    # 2. Creating the figure
    fig, ax = plt.subplots(figsize=(9, 6))
    
    # 3. Plotting Vertical Bars (Matching your image)
    bars = ax.bar(
        attrition_age.index, 
        attrition_age.values, 
        color=['#B85C1F','#F08080','#888888','#FFD700', '#000080'], # Matching the burnt orange/brown in your image
        width=0.5
    )
    
    # 4. Adding Value Labels on top of bars
    ax.bar_label(bars, padding=3, fontsize=12, fontweight='bold')
    
    # 6. Final Styling
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.yaxis.set_visible(False) # Hide Y-axis as we have labels on top
    
    fig.patch.set_alpha(0)
    ax.set_facecolor('none')
    
    plt.tight_layout()
    st.pyplot(fig)
    

with col2:
    st.markdown("#### Attrition by Marital Status")
    marital_status_attrition = df.groupby('Marital Status')['Total Attrition'].sum().sort_values(ascending=True)
    
    fig, ax = plt.subplots(figsize=(9, 6))
    
    bars=ax.bar(
        marital_status_attrition.index, 
        marital_status_attrition.values, 
        color=['#C04090', '#205090', '#F18C10'], 
        width=0.5
    )
    ax.bar_label(bars, padding=3, fontsize=12, fontweight='bold')
    
    # Styling
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.yaxis.set_visible(False) # Hide Y-axis as we have labels on top
    
    fig.patch.set_alpha(0)
    ax.set_facecolor('none')
    
    plt.tight_layout()
    st.pyplot(fig)

col1,col2=st.columns(2)

with col1:
    with st.expander("View data of Attrition by Age Group:"):
        attrition_age_df = df.groupby('CF_age band', as_index=False)['Total Attrition'].sum()
        st.write(attrition_age_df.T.style.background_gradient(cmap="Blues"))
        csv = attrition_age_df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Data", data=csv, file_name="Attrition_by_Age_Group.csv", mime="text/csv")
        
        
with col2:
    with st.expander("View data of Attrition by Marital Status:"):
        marital_status_attrition_df = df.groupby('Marital Status', as_index=False)['Total Attrition'].sum()
        st.write(marital_status_attrition_df.T.style.background_gradient(cmap="Blues"))
        csv = marital_status_attrition_df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Data", data=csv, file_name="Attrition_by_Marital_Status.csv", mime="text/csv")        

