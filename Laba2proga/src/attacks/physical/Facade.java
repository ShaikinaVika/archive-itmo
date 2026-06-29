package attacks.physical;
import ru.ifmo.se.pokemon.*;

final public class Facade extends PhysicalMove {
    boolean flag = false;
    public Facade(){
        super(Type.NORMAL,70,100);
    }
    protected double calcBaseDamage(Pokemon att, Pokemon def){
        if (att.getCondition()==Status.BURN || att.getCondition()==Status.POISON || att.getCondition()==Status.PARALYZE){
            flag = true;
            return  2*super.calcBaseDamage(att, def);
        } else {
            return super.calcBaseDamage(att, def);
        }
    }
    protected String describe(){
        if (flag) {
            return "использует Facade и наносит двойной урон";
        }
        else {
            return "использует Facade и наносит урон";
        }
    }
}
