class Node
{
    int data;
    Node Next;
    Node(int data)
    {
        this.data=data;
        this.Next=null;
    }
}
public class LinkedList {
    public static void main(String[] args) {
        Node first=new Node(10);
        Node second=new Node(20);
        Node third=new Node(30);
        first.Next=second;
        second.Next=third;
        System.out.println(first.data);
        System.out.println(first.Next);   
    }
}