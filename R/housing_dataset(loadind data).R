#Load the data 
housing <-read.csv("C:/Users/sunny/Downloads/Housing.csv")
#print top 6 observations
head(housing)
str(housing)
summary(housing)

install.packages("psych")
library(psych)
psych::describe(housing)

install.packages("ggplot2")
library(ggplot2)
#building the histogram
ggplot(housing,aes(housing[,6]))+
geom_histogram(aes(y=..density..),fill="red")+
geom_density()
hist(housing[,6],col="red")

install.packages("reshape")
library(reshape)
meltdata<-melt(housing)
p<-ggplot(meltdata, aes(factor(variable),value))
p+geom_boxplot()+facet_wrap(~variables, scale="free")

install.packages("corrgram")
library(corrgram)
corrgram(housing, order=TRUE)    #no value are present ,should relate based on the color
cor(housing)
